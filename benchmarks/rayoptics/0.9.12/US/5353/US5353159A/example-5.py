"""Zoom lens, 9 elements, 36.2 to 67.55 mm, f/4.5 to 7.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d11, d17
    1: (3.5, 9.991, 6.999307),
    2: (7.176, 6.315, 17.472051),
    3: (9.991, 3.5, 31.617183),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 2.8521e-05, -1.1137e-07, 4.6633e-09, -5.5713e-11),
}  # fmt: skip


def rows(d3, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (13.6452, 1.4695, 1.80518),  # 1
        (10.8335, 2.5091, 1.48749),
        (18.9729, d3, None),
        (0.0, 1.8, None),
        (-10.8293, 1.0, 1.58913),  # 5
        (-28.1982, 1.9787, None),
        (157.63, 2.3351, 1.6398),
        (-20.0441, 0.4943, None),
        (40.9546, 1.0004, 1.80518),
        (16.0579, 3.9815, 1.60729),  # 10
        (-25.7306, d11, None),
        (-21.1326, 2.4384, 1.6398),
        (-15.3146, 0.2, None),
        (-30.6754, 1.4, 1.7725),
        (-448.7953, 4.6, None),  # 15
        (-14.6285, 1.7, 1.72916),
        (-43.8083, d17, None),  # 17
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
