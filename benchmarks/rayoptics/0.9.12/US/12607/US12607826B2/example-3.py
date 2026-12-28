"""US12607826B2/example-3: wide-angle lens, 12 elements, 4.75 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 4.75 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (30.693, 1.75, (2.001, 29.1)),  # 1
    (10.349, 6.11, None),
    (13.633, 0.95, (1.95375, 32.3)),
    (9.7, 7.11, None),
    (-14.738, 0.95, (1.883, 40.8)),  # 5
    (46.991, 2.6, None),
    (-30.443, 3.65, (2.00069, 25.5)),
    (-12.138, 0.87, None),
    (-10.704, 1.5, (1.58313, 59.4)),
    (-13.292, 2.0, None),  # 10
    (0.0, 13.0, (2.001, 29.1)),
    (0.0, 3.0, None),
    (0.0, 0.5, None),  # 13: stop
    (25.744, 0.7, (1.90043, 37.4)),
    (10.952, 3.8, (1.54072, 47.2)),  # 15
    (-17.073, 0.25, None),
    (0.0, 12.0, (2.001, 29.1)),
    (0.0, 2.4, None),
    (15.444, 3.33, (1.43875, 94.7)),
    (-13.632, 0.2, None),  # 20
    (-17.826, 0.85, (1.83481, 42.7)),
    (13.68, 4.08, (1.497, 81.5)),
    (-20.838, 0.3, None),
    (21.402, 0.75, (1.90043, 37.4)),
    (10.309, 6.04, (1.497, 81.5)),  # 25
    (-26.154, 13.51, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 1.30637e-05, -1.6101e-07, 1.57831e-09, -2.84708e-11),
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
