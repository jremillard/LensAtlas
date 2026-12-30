"""Zoom lens, 11 elements, 1 to 16.26 mm, f/1.65 to 2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d16, d21, d27
    1: (0.17, 6.91, 2.84, 0.36, 0.26016),
    2: (5.71, 1.37, 1.81, 1.4, 0.253637),
    3: (6.77, 0.31, 2.84, 0.36, 0.261007),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (5.08441, -0.00303317, 0.000139008, -0.000158091, 2.50754e-05),
    17: (12.5182, -0.00133045, -0.000315692, 0.000146895, -2.60503e-05),
}  # fmt: skip


def rows(d5, d13, d16, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (14.762, 0.31, 1.84666),  # 1
        (7.082, 1.02, 1.603112),
        (-73.397, 0.04, None),
        (6.358, 0.58, 1.719995),
        (16.698, d5, None),  # 5
        (8.119, 0.16, 1.882997),
        (1.46, 0.69, None),
        (-3.981, 0.15, 1.804),
        (11.327, 0.11, None),
        (3.505, 0.6, 1.84666),  # 10
        (-7.006, 0.03, None),
        (-5.594, 0.15, 1.772499),
        (29.656, d13, None),
        (0.0, 2.55, None),
        (7.82, 0.64, 1.583126),  # 15
        (-51.413, d16, None),
        (10.287, 0.55, 1.583126),
        (-12.951, 0.03, None),
        (4.319, 0.18, 1.84666),
        (2.506, 0.95, 1.48749),  # 20
        (-13.939, d21, None),
        (0.0, 0.36, 1.51633),
        (0.0, 0.73, None),
        (0.0, 0.25, 1.55),
        (0.0, 3.64, 1.58913),  # 25
        (0.0, 0.44, 1.52),
        (0.0, d27, None),  # 27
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
