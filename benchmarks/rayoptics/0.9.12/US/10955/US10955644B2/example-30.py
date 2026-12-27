"""US10955644B2/example-30: zoom lens, 19 elements, 102 to 392.05 mm, f/4.48 to 5.75. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, d5, d10, d12, d25, d28, d30
    1: (102.0, 4.48, 2.5, 73.51, 7.24, 4.95, 25.92, 12.1),
    2: (200.04, 5.0, 41.23, 34.25, 7.77, 8.78, 22.42, 11.78),
    3: (392.05, 5.75, 70.13, 1.5, 11.62, 2.99, 24.99, 14.99),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, 3.44088e-06, -3.2506e-09, 8.76064e-13),
    24: (0.0, -6.00773e-06, -5.56644e-09, 1.21892e-11),
    25: (0.0, 4.89884e-06, 1.83191e-09, 4.21625e-12),
}  # fmt: skip


def rows(d5, d10, d12, d25, d28, d30):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (103.839, 9.5, (1.48749, 70.23)),  # 1
        (-3553.791, 0.2, None),
        (99.088, 2.6, (1.8045, 39.64)),
        (55.878, 12.3, (1.43875, 94.66)),
        (691.346, d5, None),  # 5
        (509.75, 2.2, (1.618, 63.4)),
        (33.065, 5.21, (1.85478, 24.8)),
        (53.098, 4.21, None),
        (-85.112, 1.8, (1.6968, 55.53)),
        (156.979, d10, None),  # 10
        (51.369, 6.0, (1.71999, 50.23)),
        (-1297.362, d12, None),
        (31.119, 6.77, (1.497, 81.54)),
        (289.694, 3.1, None),
        (-667.118, 1.5, (2.001, 29.13)),  # 15
        (33.024, 6.75, (1.497, 81.54)),
        (-103.992, 3.5, None),
        (116.339, 3.7, (1.8, 29.84)),
        (-35.778, 1.15, (1.79952, 42.22)),
        (49.258, 2.25, None),  # 20
        (-150.479, 1.15, (1.79952, 42.22)),
        (132.407, 7.48, None),
        (0.0, 1.5, None),  # 23: stop
        (26.166, 5.5, (1.61881, 63.85)),
        (-117.137, d25, None),  # 25
        (139.677, 1.0, (1.6968, 55.53)),
        (17.208, 2.2, (1.8081, 22.76)),
        (21.667, d28, None),
        (-96.555, 1.0, (1.7725, 49.6)),
        (59.001, d30, None),  # 30
        (104.432, 5.0, (1.68893, 31.07)),
        (-24.041, 0.2, None),
        (-24.13, 1.5, (1.94595, 17.98)),
        (-37.995, 37.12, None),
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
print(json.dumps(out))
