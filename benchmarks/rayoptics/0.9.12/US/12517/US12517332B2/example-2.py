"""US12517332B2/example-2: wide-angle lens, 18 elements, -4.32 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = -4.32 / 2.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.141, 1.2, (2.00069, 25.5)),  # 1
    (10.869, 6.18, None),
    (13.527, 1.0, (1.8081, 22.8)),
    (6.393, 4.23, None),
    (23.297, 0.7, (1.58313, 59.4)),  # 5
    (4.827, 2.48, None),
    (0.0, 10.0, (1.883, 40.8)),
    (0.0, 0.2, None),
    (0.0, 0.5, None),  # 9: stop
    (25.867, 1.0, (1.85478, 24.8)),  # 10
    (17.257, 3.16, (1.59522, 67.7)),
    (-10.197, 1.56, None),
    (21.254, 4.94, (1.59522, 67.7)),
    (-54.738, 0.2, None),
    (12.169, 5.73, (1.59522, 67.7)),  # 15
    (-29.178, 1.19, None),
    (-12.705, 1.2, (1.85478, 24.8)),
    (10.564, 3.54, None),
    (21.21, 4.69, (2.001, 29.1)),
    (-16.249, 0.77, None),  # 20
    (-13.498, 0.8, (1.738, 32.3)),
    (-42.853, 0.2, None),
    (57.926, 6.02, (1.72916, 54.7)),
    (-44.752, 26.32, None),
    (323.471, 3.72, (2.00069, 25.5)),  # 25
    (-40.326, 6.86, None),
    (22.451, 4.1, (1.43875, 94.7)),
    (-24.522, 1.0, (1.66565, 35.6)),
    (-106.18, 14.11, None),
    (-58.41, 1.0, (1.90366, 31.3)),  # 30
    (14.624, 4.3, (1.43875, 94.7)),
    (-15.607, 0.2, None),
    (22.815, 7.33, (1.48749, 70.2)),
    (-129.473, 0.61, None),
    (31.689, 3.32, (1.48749, 70.2)),  # 35
    (51.175, 24.98, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -9.73252e-04, -2.35587e-06, 2.89929e-07, -1.39245e-09),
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
