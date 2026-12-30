"""Zoom lens, 13 elements, 38.9904 to 154.0058 mm, f/4.05 to 11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d19, d25
    1: (2.1456, 4.4282, 3.1446, 16.8858, 9.1062),
    2: (12.6142, 2.4447, 5.1281, 8.985, 30.8789),
    3: (25.1214, 1.2621, 6.3107, 1.8869, 70.4949),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -2.11756e-05, -5.3809e-08, -1.35276e-09, 9.4562e-12),
}  # fmt: skip


def rows(d3, d9, d11, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (73.7417, 4.039, 1.48749),  # 1
        (-41.5811, 1.388, 1.86074),
        (-63.8257, d3, None),
        (-41.0313, 1.136, 1.79668),
        (21.9975, 0.884, None),  # 5
        (18.896, 3.155, 1.78472),
        (-125.8654, 1.01, None),
        (-21.0597, 1.136, 1.79668),
        (-222.7733, d9, None),
        (440.0524, 2.146, 1.5168),  # 10
        (-20.2051, d11, None),
        (0.0, 2.272, None),
        (-44.701, 1.262, 1.58518),
        (-65.6383, 0.379, None),
        (27.9565, 3.408, 1.48749),  # 15
        (-15.0304, 1.262, 1.86074),
        (-24.8801, 2.019, None),
        (-26.1571, 1.641, 1.49108),
        (-21.9891, d19, None),
        (-63.2306, 3.155, 1.80458),  # 20
        (-22.5326, 0.252, None),
        (-53.6801, 1.262, 1.79668),
        (-215.3584, 4.291, None),
        (-15.1445, 1.515, 1.77279),
        (-832.1512, d25, None),  # 25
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
