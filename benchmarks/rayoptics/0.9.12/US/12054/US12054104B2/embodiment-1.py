"""US12054104B2/embodiment-1: wide-angle lens, 6 elements, 3.462 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.462 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.888, 1.2, (1.569, 56)),  # 1
    (3.611, 2.61, None),
    (1243.35, 0.8, (1.497, 81.6)),
    (4.165, 0.64, None),
    (7.122, 3.16, (2.001, 25.4)),  # 5
    (-21.368, 0.15, None),
    (0.0, 0.67, None),  # 7: stop
    (-7.175, 0.65, (1.847, 23.8)),
    (5.476, 2.55, (1.755, 52.3)),
    (-5.666, 0.1, None),  # 10
    (6.776, 3.37, (1.497, 81.6)),
    (-8.612, 0.3, None),
    (0.0, 0.4, (1.517, 64.21)),
    (0.0, 4.285, None),
    (0.0, 0.4, (1.517, 64.21)),  # 15
    (0.0, 0.125, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (-0.332, -5.556e-04, 7.015e-05, -3.241e-06, 1.517e-07, 1.054e-10),
    12: (-1.325, 1.05e-03, -6.86e-05, 1.659e-05, -1.224e-06, 4.111e-08),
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
