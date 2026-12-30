"""Zoom lens, 16 elements, 29 to 101.5 mm, f/3.86 to 5.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d24, d30
    1: (1.8, 23.15, 10.14, 39.00865),
    2: (17.95, 10.02, 8.31, 55.844091),
    3: (36.6, 1.35, 8.09, 74.309698),
}

ASPHERES = {  # surface: K, A4, A6, A8
    24: (18111.2, 1.77443e-06, -2.39986e-08, -5.47733e-11),
}  # fmt: skip


def rows(d5, d13, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (233.84, 1.8, 1.84666),  # 1
        (98.856, 6.0, 1.658296),
        (-305.171, 0.15, None),
        (51.919, 3.0, 1.603112),
        (80.974, d5, None),  # 5
        (33.135, 1.2, 1.850259),
        (14.698, 6.73, None),
        (-66.153, 1.0, 1.712995),
        (34.324, 0.2, None),
        (24.112, 4.2, 1.84666),  # 10
        (-131.824, 1.35, None),
        (-32.019, 1.0, 1.743198),
        (-263.558, d13, None),
        (0.0, 1.0, None),
        (47.41, 0.9, 1.800999),  # 15
        (12.758, 4.3, 1.6779),
        (114.951, 0.2, None),
        (26.51, 3.0, 1.6779),
        (-125.081, 1.3, None),
        (-47.415, 3.0, 1.84666),  # 20
        (-18.117, 0.9, 1.717362),
        (-311.396, 1.8, None),
        (195.852, 1.8, 1.67),
        (7619.687, d24, None),
        (-30.835, 2.5, 1.568728),  # 25
        (-21.996, 0.2, None),
        (72.912, 4.8, 1.518206),
        (-28.835, 2.18, None),
        (-18.744, 1.4, 1.850259),
        (-51.138, d30, None),  # 30
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
