"""US12736779B2/table-11: miniature camera lens, 8 elements, 6.231 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.231 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (100.0, 0.8, (1.7725, 49.62)),  # 1
    (4.317, 2.903, None),
    (-802.372, 3.0, (1.6561, 21.24)),
    (-11.376, -0.234, None),
    (0.0, 1.446, None),  # 5: stop
    (22.273, 3.0, (1.7421, 49.25)),
    (-7.372, 0.5, None),
    (-11.534, 1.01, (1.6561, 21.24)),
    (16.572, 0.103, None),
    (100.0, 3.0, (1.5365, 56.5)),  # 10
    (-7.206, 0.105, None),
    (9.482, 1.536, (1.6561, 21.24)),
    (4.939, 0.793, None),
    (29.726, 2.925, (1.5365, 56.5)),
    (-10.189, 0.139, None),  # 15
    (52.655, 3.0, (1.5365, 56.5)),
    (30.592, 0.8, None),
    (0.0, 0.9, (1.5168, 64.17)),
    (0.0, 2.9, None),
    (0.0, 0.847, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.252e-05, -1.403e-05, 1.828e-06, -4.426e-08),
    4: (0.0, 7.289e-05, -1.41e-05, 1.82e-06, -6.845e-08),
    6: (0.0, -3.556e-04, 1.563e-05, -8.294e-08, -6.856e-10),
    7: (0.0, 1.31e-03, -8.12e-05, 3.291e-06, -4.124e-08),
    8: (0.0, 1.037e-03, -1.184e-04, 5.996e-06, -1.127e-07),
    9: (0.0, 5.55e-04, -1.132e-05, 2.727e-07, -2.295e-08),
    10: (0.0, 4.008e-03, -1.155e-04, 1.231e-06, 1.676e-08),
    11: (0.0, 3.27e-03, -1.13e-04, 3.627e-06, -3.107e-08),
    12: (0.0, -4.081e-03, 1.417e-04, 3.883e-07, -8.635e-08),
    13: (0.0, -6.718e-03, 3.487e-04, -1.491e-05, 5.784e-07),
    14: (0.0, 2.009e-03, -1.31e-04, 7.935e-06, -2.08e-07),
    15: (0.0, 2.177e-03, -5.898e-05, 3.791e-06, -1.061e-07),
    16: (0.0, 1.531e-04, -3.789e-05, 3.093e-06, -8.165e-08),
    17: (0.0, -1.412e-03, 2.123e-05, -4.607e-07, -2.773e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
