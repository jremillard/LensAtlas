"""US9817217B2/example-2: camera lens, 5 elements, 5.52 mm, f/1.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.52 / 1.59

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-29.642, 0.8, (1.51633, 64.14)),  # 1
    (4.197, 0.29, None),
    (5.97, 1.49, (1.92286, 18.9)),
    (22.816, 0.17, None),
    (0.0, 1.18, None),  # 5: stop
    (-4.278, 1.71, (1.89286, 20.36)),
    (17.795, 2.3, (1.804, 46.58)),
    (-5.697, 0.15, None),
    (7.285, 2.95, (1.61881, 63.85)),
    (-12.62, 1.0, None),  # 10
    (0.0, 0.3, (1.54437, 70.71)),
    (0.0, 5.25, None),
    (0.0, 0.4, (1.5068, 46.07)),
    (0.0, 1.002014, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.06384, -6.02437e-04, -2.72886e-06, -1.94106e-08, -1.02174e-09),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
