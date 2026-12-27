"""US9081166B2/embodiment-3: camera lens, 11 elements, 1 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1 / 1.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.6437, 0.1991, (1.713, 53.9)),  # 1
    (4.8713, 0.1107, None),
    (1.1959, 0.0303, (1.757, 47.7)),
    (2.2031, 0.0012, (1.52184, 52.1)),
    (2.7374, 0.0652, None),  # 5
    (-3.192, 0.0182, (1.90366, 31.3)),
    (0.4635, 0.1269, (1.62041, 60.3)),
    (-1.4086, -0.0063, None),
    (0.0, 0.0242, None),  # 9: stop
    (6.6732, 0.0194, (1.713, 53.9)),  # 10
    (0.4848, 0.1725, None),
    (0.5697, 0.0592, (1.80139, 45.4)),
    (10.2487, 0.0246, None),
    (-3.9939, 0.0145, (1.69895, 30)),
    (0.7777, 0.0638, None),  # 15
    (0.7264, 0.0758, (1.62262, 58.2)),
    (-0.9939, 0.1114, None),
    (0.9111, 0.031, (2.001, 29.1)),
    (4.5047, 0.1006, None),
    (-0.3324, 0.0145, (1.53172, 48.8)),  # 20
    (2.2687, 0.149393, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 1.29038e+00, -1.61668e+00, 1.54259e+01, 8.31017e+00),
    12: (0.0, 1.81413e+00, 6.17009e+00, -1.06518e+01, -3.34452e+02),
    13: (0.0, 3.16602e+00, 0.0, 0.0, 0.0),
    16: (0.0, 2.99114e+00, -1.05307e+01, 1.38336e+02, -1.03341e+03),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
