"""Zoom lens, 11 elements, 39.5 to 100.8 mm, f/4.66 to 6.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d19, d23
    1: (1.709, 12.442, 20.452, 9.619795),
    2: (12.374, 8.97, 10.339, 26.35472),
    3: (17.912, 5.302, 2.027, 53.02688),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -2.0573e-07, -1.7169e-08, -1.6365e-11, 4.4883e-12),
}  # fmt: skip


def rows(d6, d10, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (349.9503, 1.5, 1.80518),  # 1
        (42.193, 1.0973, None),
        (70.9524, 3.57, 1.63854),
        (-382.0492, 0.2, None),
        (32.5644, 4.5, 1.54814),  # 5
        (-220.5084, d6, None),
        (-47.9514, 1.2622, 1.735),
        (16.4175, 0.6324, None),
        (18.1342, 2.7671, 1.80518),
        (60.365, d10, None),  # 10
        (0.0, 2.35, None),
        (-80.2003, 2.6, 1.62374),
        (-23.3793, 0.1624, None),
        (18.1182, 3.432, 1.56873),
        (-82.4988, 0.8538, None),  # 15
        (-28.6287, 1.6178, 1.8061),
        (26.6319, 2.1808, None),
        (87.2734, 3.2322, 1.56873),
        (-20.1861, d19, None),
        (-38.1009, 3.65, 1.7495),  # 20
        (-20.1587, 2.9373, None),
        (-18.0802, 1.6014, 1.7725),
        (418.7028, d23, None),  # 23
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
