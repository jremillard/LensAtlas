"""Zoom lens, 8 elements, 28.82 to 82.8 mm, f/4.5 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d17
    1: (44.55, 7.42, 38.957598),
    2: (17.54, 5.36, 54.785885),
    3: (2.0, 3.23, 80.758806),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -3.4698e-05, -5.759e-08, 2.1514e-10, -3.0408e-12),
}  # fmt: skip


def rows(d6, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (58.128, 2.07, 1.72916),  # 1
        (26.925, 7.95, None),
        (170.728, 1.6, 1.734),
        (35.33, 3.95, None),
        (30.091, 3.83, 1.78472),  # 5
        (48.099, d6, None),
        (21.734, 3.81, 1.5725),
        (-346.256, 0.13, None),
        (33.12, 2.28, 1.63854),
        (62.532, 1.46, None),  # 10
        (-55.771, 1.0, 1.78472),
        (67.074, 2.76, None),
        (0.0, d13, None),
        (36.192, 4.54, 1.65844),
        (-37.405, 2.92, None),  # 15
        (-50.215, 1.38, 1.757),
        (66.89, d17, None),  # 17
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
