"""US11199686B2/embodiment-1: wide-angle lens, 7 elements, 1.429 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.429 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.467, 2.6, (1.945, 17.9)),  # 1
    (5.152, 4.378, None),
    (-19.238, 1.652, (1.743, 49.3)),
    (3.442, 1.66, None),
    (0.0, 5.2, (1.945, 17.9)),  # 5
    (0.0, 0.5, None),
    (10.419, 1.313, (1.922, 20.8)),
    (-16.341, 1.287, None),
    (0.0, 0.0, None),  # 9: stop
    (5.65, 1.07, (1.833, 37.2)),  # 10
    (83.268, 1.057, None),
    (-14.545, 0.48, (1.945, 17.9)),
    (2.707, 1.555, (1.755, 52.3)),
    (-19.636, 0.84, None),
    (3.306, 2.015, (1.497, 81.5)),  # 15
    (-193.026, 0.776, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.3, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 0.377, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-9.87, 9.48e-04, -7.06e-05, 2.98e-06, -4.8e-08),
    4: (-2.71, 9.74e-03, -1.53e-04, -1.49e-05, 3.14e-06),
    15: (-0.942, -1.23e-03, 2.64e-04, -2.19e-05, 1.39e-06),
    16: (-58.8, -6.81e-06, 2.32e-04, -2.87e-05, 1.63e-06),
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
