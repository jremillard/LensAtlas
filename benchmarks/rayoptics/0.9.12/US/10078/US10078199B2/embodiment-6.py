"""US10078199B2/embodiment-6: miniature camera lens, 7 elements, 3.225 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.225 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.58880613, 2.952, (1.65, 21.4)),  # 1
    (15.14660988, 2.502, None),
    (-17.11787985, 1.612, (1.565, 58)),
    (5.645899166, 2.806, None),
    (16.69069701, 15.648, (1.661, 20.4)),  # 5
    (21.01131228, 0.641, None),
    (0.0, -0.591, None),  # 7: stop
    (8.404304679, 6.204, (1.565, 58)),
    (-4.888053033, 0.613, None),
    (5.460121639, 1.769, (1.65, 21.4)),  # 10
    (2.470128306, 1.943, None),
    (4.30623506, 4.191, (1.565, 58)),
    (-15.16595146, 0.155, None),
    (2.880757944, 0.378, (1.514, 56.8)),
    (2.57958575, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.425, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2.776147, 1.688104e-05, 2.68588e-07, -1.679031e-09, 6.312778e-11),
    2: (1.599258, -1.418257e-04, 1.235113e-06, 2.031855e-08, 1.57849e-09),
    3: (-29.82399, 2.001343e-04, 1.441778e-06, 2.734199e-09, -8.158221e-10),
    4: (-0.224443, 1.815472e-04, 1.198923e-05, 3.946013e-07, -3.051636e-08),
    5: (-17.53687, 8.46032e-05, 6.199292e-06, 1.825169e-07, 4.04796e-10),
    6: (26.63775, -5.026247e-05, 9.789832e-06, 6.379291e-07, -9.661097e-08),
    8: (0.1794173, -2.383244e-05, 3.782462e-06, -5.444996e-07, -3.048912e-08),
    9: (-4.256436, -3.925841e-04, -4.322887e-05, 1.395285e-06, -3.412319e-08),
    10: (-5.841253, 2.775979e-04, -1.378717e-04, 1.709216e-06, -1.144929e-07),
    11: (-2.519374, -6.338307e-04, -2.570564e-05, -1.341494e-05, 5.416232e-07),
    12: (-0.04118244, -7.128102e-04, 5.104818e-05, 2.660298e-07, -4.899592e-08),
    13: (25.73948, 3.592396e-03, 1.40851e-03, -2.338729e-04, 2.545661e-05),
    14: (-4.682504, -5.156569e-05, -1.831122e-03, -3.307368e-06, 1.13734e-05),
    15: (-1.628285, -1.385546e-02, -6.329142e-04, -1.461514e-04, 2.136023e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
