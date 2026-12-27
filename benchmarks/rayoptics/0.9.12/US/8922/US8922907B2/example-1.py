"""US8922907B2/example-1: zoom lens, 12 elements, 18.54 to 145.5 mm, f/3.6 to 5.81. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d18, d24
    1: (18.54, 3.595, 1.708, 19.609, 18.257, 39.769978),
    2: (33.356, 4.366, 13.133, 11.878, 9.088, 52.520307),
    3: (145.5, 5.814, 41.052, 0.8, 1.1, 82.65251),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.724, 8.53392e-06, 2.05878e-08, -2.0013e-10, 1.33114e-12),
    21: (1.0, -1.38229e-05, 1.5445e-08, -1.80353e-10, 8.58685e-13),
}  # fmt: skip


def rows(d5, d13, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (153.9387, 1.3, (1.84666, 23.83)),  # 1
        (64.3709, 5.2, (1.618, 63.4)),
        (-267.6669, 0.1, None),
        (41.725, 2.5, (1.755, 52.3)),
        (75.741, d5, None),  # 5
        (54.5588, 1.15, (1.816, 46.62)),
        (12.5732, 5.35, None),
        (-35.671, 0.75, (1.883, 40.77)),
        (42.4133, 0.1, None),
        (25.9546, 3.45, (1.8081, 22.76)),  # 10
        (-30.0727, 1.46, None),
        (-17.1481, 0.75, (1.816, 46.62)),
        (-57.6169, d13, None),
        (0.0, 1.6, None),  # 14: stop
        (35.9163, 0.8, (2.00069, 25.46)),  # 15
        (25.8859, 0.35, None),
        (30.2906, 2.55, (1.59282, 68.62)),
        (-78.4084, d18, None),
        (23.0, 4.02, (1.55332, 71.69)),
        (-778.8285, 5.99, None),  # 20
        (173.7078, 3.0, (1.883, 40.77)),
        (20.8382, 0.5, None),
        (23.3724, 9.64, (1.497, 81.54)),
        (-31.1559, d24, None),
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
