"""US9013805B2/example-1: zoom lens, 18 elements, 18.386 to 266.596 mm, f/3.55 to 6.65. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d14, d24, d33, d35
    1: (18.386, 3.55, 1.089, 41.41, 14.178, 34.007, 2.00121),
    2: (70.012, 5.21, 34.831, 18.41, 7.378, 64.958, 2.003604),
    3: (266.596, 6.65, 59.665, 3.475, 3.491, 85.997, 2.006149),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    8: (-0.4480528, 0.0, 3.229389e-06, 0.0, -5.366086e-09, 0.0, 4.389442e-12, 0.0, 6.074069e-14),
    21: (0.0, -9.836083e-06, 1.02486e-05, -6.414006e-07, 2.854403e-08, 2.717068e-09, -7.349497e-11, -1.713001e-11, 6.326875e-13),
    25: (0.0, 2.357053e-05, -1.747715e-05, -3.023556e-07, 1.881154e-07, -2.500011e-08, 1.24163e-09, -2.830553e-13, -1.370514e-12),
    26: (0.0, 9.831502e-06, 3.822113e-07, 4.572721e-09, -5.792114e-10, -7.093749e-11, -5.303579e-12, -2.793898e-13, -4.437006e-15),
    32: (0.0, -1.07422e-05, 1.278697e-07, -3.028724e-07, -3.683762e-09, 2.619424e-09, 7.71093e-11, -2.597491e-11, 1.073806e-12),
}  # fmt: skip


def rows(d5, d14, d24, d33, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (87.3686, 1.65, (1.84661, 23.9)),  # 1
        (61.5869, 9.21, (1.497, 81.5)),
        (-84254.3362, 0.2, None),
        (67.2499, 5.14, (1.618, 63.3)),
        (191.299, d5, None),  # 5
        (133.9024, 1.25, (1.883, 40.8)),
        (18.3386, 8.239, None),
        (-55.2416, 0.2, (1.52771, 41.8)),
        (-55.7648, 1.0, (1.83481, 42.7)),
        (62.5699, 0.749, None),  # 10
        (38.6488, 5.85, (1.80809, 22.8)),
        (-38.4249, 0.32, None),
        (-34.1419, 1.0, (1.755, 52.3)),
        (107.7468, d14, None),
        (0.0, 1.0, None),  # 15: stop
        (35.3365, 3.457, (1.58267, 46.4)),
        (-51.8449, 0.776, None),
        (29.0763, 4.74, (1.497, 81.5)),
        (-32.2045, 1.0, (1.90366, 31.3)),
        (222.8475, 2.573, None),  # 20
        (-62.5586, 1.5, (1.80348, 40.4)),
        (24.1648, 0.5, None),
        (25.7957, 2.665, (1.84661, 23.9)),
        (70.6543, d24, None),
        (47.9627, 4.569, (1.5156, 63.1)),  # 25
        (-43.6871, 1.842, None),
        (44.4536, 0.9, (1.92286, 20.9)),
        (23.2918, 6.186, (1.51742, 52.4)),
        (-51.6319, 2.196, None),
        (-207.5064, 2.917, (1.84661, 23.9)),  # 30
        (-35.5402, 0.49, None),
        (-37.9961, 1.5, (1.80348, 40.4)),
        (57.3972, d33, None),
        (0.0, 3.7, (1.5168, 64.2)),
        (0.0, d35, None),  # 35
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
