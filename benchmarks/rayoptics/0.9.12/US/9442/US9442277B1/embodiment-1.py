"""US9442277B1/embodiment-1: wide-angle lens, 7 elements, 2.708 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.708 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (13.451, 0.725, (1.806, 40.9)),  # 1
    (4.696, 1.916, None),
    (7.285, 0.978, (1.809, 40.4)),
    (2.238, 1.66, None),
    (16.605, 5.619, (1.834, 37.2)),  # 5
    (-7.274, 1.792, None),
    (0.0, -0.06, None),  # 7: stop
    (5.882, 1.885, (1.639, 55.4)),
    (-7.396, 0.925, None),
    (-5.493, 0.7, (1.762, 26.5)),  # 10
    (3.585, 2.231, (1.497, 81.5)),
    (-9.915, 0.15, None),
    (6.075, 2.306, (1.495, 81)),
    (-14.117, 0.502, None),
    (0.0, 0.5, (1.517, 64.2)),  # 15
    (0.0, 2.173, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -3.5631e-03, 2.8145e-05, 5.8945e-07, 0.0, 0.0, 0.0),
    4: (-0.8015, -2.1755e-03, -1.8533e-04, 6.6918e-06, 0.0, 0.0, 0.0),
    13: (-1.7398, 2.7408e-04, -5.5668e-05, -6.6867e-07, -1.1378e-07, -2.7097e-09, 4.8407e-10),
    14: (0.0, 2.9458e-03, -1.2089e-04, -6.1697e-06, 5.3667e-08, 1.5205e-09, 1.8162e-10),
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
