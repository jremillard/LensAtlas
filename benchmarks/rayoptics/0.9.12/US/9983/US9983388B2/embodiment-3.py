"""US9983388B2/embodiment-3: miniature camera lens, 5 elements, 2.731 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.731 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.210307662, 4.83, (1.565, 58)),  # 1
    (1.627501875, 11.405, None),
    (0.0, -0.92, None),  # 3: stop
    (5.214451138, 2.183, (1.565, 54.5)),
    (-5.893691842, 1.59, None),  # 5
    (-34.6676641, 0.692, (1.661, 20.4)),
    (2.653668433, 0.119, None),
    (3.309623308, 2.323, (1.565, 58)),
    (-8.338823743, 0.05, None),
    (5.233494662, 1.859, (1.565, 58)),  # 10
    (-11.47177344, 0.45, None),
    (0.0, 0.85, (1.517, 23.89)),
    (0.0, 0.936, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.387351, 5.045807e-04, -1.070464e-05, 3.374693e-08, -1.083787e-11),
    2: (-2.10734, 9.119149e-03, -1.866239e-04, 2.588819e-05, -1.366709e-06),
    4: (-2.711023, 1.461953e-03, 1.159809e-05, 4.261548e-07, 8.124779e-08),
    5: (-1.7357026, 4.530981e-03, -3.476671e-04, 2.352257e-05, -6.807276e-07),
    6: (25.11352, -6.644808e-03, 6.50037e-04, -1.127676e-04, 5.698622e-06),
    7: (-5.645236, 3.928777e-05, 8.369361e-05, -1.343127e-05, -5.767948e-07),
    8: (-6.972399, 2.467368e-03, -1.739035e-04, 2.819731e-06, 2.419965e-07),
    9: (0.316108, 1.592421e-03, -1.311723e-04, -4.208296e-05, 4.910059e-06),
    10: (0.136929, -1.037582e-03, 1.997006e-04, -7.836725e-06, 6.53289e-07),
    11: (2.999937, 2.170865e-03, 1.061742e-03, -3.716442e-05, 2.319439e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
