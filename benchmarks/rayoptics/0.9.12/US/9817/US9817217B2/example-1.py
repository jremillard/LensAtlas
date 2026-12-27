"""US9817217B2/example-1: camera lens, 5 elements, 5.53 mm, f/1.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.53 / 1.57

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-20.0, 0.8, (1.51633, 64.14)),  # 1
    (4.826, 1.02, None),
    (7.234, 1.51, (1.92286, 18.9)),
    (30.0, 0.97, None),
    (0.0, 0.93, None),  # 5: stop
    (-5.21, 1.8, (1.84666, 23.78)),
    (7.902, 2.58, (1.717, 47.93)),
    (-6.369, 0.15, None),
    (7.776, 2.67, (1.61881, 63.85)),
    (-12.064, 1.0, None),  # 10
    (0.0, 0.3, (1.54437, 70.71)),
    (0.0, 6.35, None),
    (0.0, 0.4, (1.5068, 46.07)),
    (0.0, 1.003022, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.10208, -5.16075e-04, -1.69452e-06, 3.12012e-08, -1.87456e-09),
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
