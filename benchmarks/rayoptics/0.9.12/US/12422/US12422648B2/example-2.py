"""US12422648B2/example-2: camera lens, 9 elements, 14.04 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 14.04 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.778, 1.5, (1.5168, 64.17)),  # 1
    (9.094, 5.242, None),
    (101.26, 1.7, (1.5365, 55.91)),
    (119.287, 0.15, None),
    (10.451, 2.66, (1.6397, 23.53)),  # 5
    (8.208, 1.842, None),
    (0.0, -0.107, None),  # 7: stop
    (29.578, 4.08, (1.768, 49.24)),
    (-18.08, 0.15, None),
    (14.714, 3.58, (1.5365, 55.91)),  # 10
    (-26.57, 0.15, None),
    (-146.08, 1.33, (1.6397, 23.53)),
    (10.912, 1.151, None),
    (35.836, 4.2, (1.5365, 55.91)),
    (-16.375, 1.612, None),  # 15
    (17.52, 2.1, (1.5365, 55.91)),
    (9.568, 0.663, None),
    (15.845, 2.02, (1.5365, 55.91)),
    (10.916, 1.0, None),
    (0.0, 1.1, (1.5168, 64.17)),  # 20
    (0.0, 2.267, None),
    (0.0, 1.1, (1.5168, 64.17)),
    (0.0, 0.015, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 7.1384e-04, -1.5294e-05, -5.8444e-08, 2.2541e-09, 0.0, 0.0),
    4: (0.0, 1.3987e-03, -3.1372e-05, -2.9836e-07, 1.2536e-08, 0.0, 0.0),
    5: (0.0, -2.8524e-04, -2.049e-06, -4.4052e-07, 1.4053e-08, 0.0, 0.0),
    6: (0.0, -1.2798e-03, 3.2463e-05, -1.2826e-06, 3.0271e-08, 0.0, 0.0),
    8: (0.0, -2.3005e-05, 1.7235e-06, -3.2494e-07, 9.4242e-09, 0.0, 0.0),
    9: (0.0, 1.0748e-04, -3.9703e-06, 9.8215e-09, 1.1364e-09, 0.0, 0.0),
    10: (0.0, -1.0462e-04, -5.1941e-06, 1.1343e-07, 1.3676e-09, 0.0, 0.0),
    11: (0.0, -7.191e-04, 2.5495e-05, -6.9616e-07, 9.3772e-09, 0.0, 0.0),
    12: (0.0, -4.9578e-04, 2.5129e-05, -8.1926e-07, 8.0481e-09, 0.0, 0.0),
    13: (0.0, -3.7098e-04, 1.541e-05, -3.0412e-07, -4.3545e-11, 0.0, 0.0),
    14: (0.0, -2.4557e-04, 6.6006e-06, 3.7419e-07, -6.9397e-09, -2.9975e-11, 0.0),
    15: (0.0, -4.4713e-04, 2.4257e-05, -4.3593e-07, 8.6957e-09, -8.654e-11, 0.0),
    16: (0.0, -1.6541e-03, 2.2847e-05, -9.2817e-08, -5.2843e-09, 6.2342e-11, 0.0),
    17: (0.0, -1.7574e-03, 2.025e-05, -1.7972e-07, 6.7875e-10, -1.6113e-12, 0.0),
    18: (0.0, -1.9079e-03, 4.0724e-05, -4.0409e-07, 1.9935e-09, -5.5138e-12, 9.3113e-15),
    19: (0.0, -1.9344e-03, 4.2892e-05, -6.7719e-07, 6.6814e-09, -3.6985e-11, 7.8129e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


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
# From surface 19, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[18:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
