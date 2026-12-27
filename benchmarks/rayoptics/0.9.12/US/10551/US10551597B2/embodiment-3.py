"""US10551597B2/embodiment-3: camera lens, 6 elements, 6.02 mm, f/1.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.02 / 1.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.65, 1.002, (1.54, 69)),  # 1
    (3.36, 4.001, None),
    (-3.6, 1.879, (1.92, 32)),
    (-4.89, 0.101, None),
    (0.0, 0.093, None),  # 5: stop
    (12.43, 1.645, (1.53, 76)),
    (-9.72, 0.982, None),
    (5.88, 2.457, (1.79, 60)),
    (12.34, 0.424, (1.93, 20)),
    (4.15, 0.848, None),  # 10
    (6.79, 2.8, (1.69, 54)),
    (-50.74, 3.569, None),
    (0.0, 0.8, (1.52, 54.5)),
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.215, -3.973e-04, -2.314e-05, -1.254e-05, 3.389e-07),
    12: (-170.0, 6.884e-06, -1.018e-04, -2.688e-06, -2.03e-07),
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
