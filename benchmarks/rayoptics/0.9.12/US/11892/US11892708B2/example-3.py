"""US11892708B2/example-3: wide-angle lens, 12 elements, 4.74 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 4.74 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (32.204, 1.75, (2.001, 29.1)),  # 1
    (10.699, 10.58, None),
    (-78.044, 0.95, (2.001, 29.1)),
    (24.653, 4.81, None),
    (-14.061, 0.95, (1.91082, 35.3)),  # 5
    (-60.746, 1.47, None),
    (-43.27, 4.57, (2.00069, 25.5)),
    (-13.755, 1.5, (1.58313, 59.4)),
    (-14.442, 7.07, None),
    (0.0, 13.0, (1.51633, 64.1)),  # 10
    (0.0, 3.0, None),
    (0.0, 0.5, None),  # 12: stop
    (40.25, 0.7, (1.8707, 40.7)),
    (12.989, 3.8, (1.54072, 47.2)),
    (-20.73, 0.25, None),  # 15
    (0.0, 12.0, (1.51633, 64.1)),
    (0.0, 1.5, None),
    (18.363, 3.55, (1.43875, 94.7)),
    (-20.988, 0.2, None),
    (-78.396, 0.85, (1.83481, 42.7)),  # 20
    (13.807, 3.95, (1.497, 81.5)),
    (-74.957, 0.3, None),
    (15.313, 0.75, (2.001, 29.1)),
    (9.426, 6.5, (1.497, 81.5)),
    (-65.349, 13.51, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 3.8208e-05, 1.00161e-07, -1.70767e-10, 4.27075e-12),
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
