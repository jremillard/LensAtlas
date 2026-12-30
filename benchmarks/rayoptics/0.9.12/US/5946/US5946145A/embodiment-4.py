"""Zoom lens, 11 elements, 39.1404 to 185.6034 mm, f/3.88 to 11.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d9, d15, d21
    1: (1.52, 3.1692, 4.4308, 20.7598, 7.9804),
    2: (13.6819, 4.2974, 3.3026, 11.9921, 29.6382),
    3: (22.0757, 5.3942, 2.2058, 7.2574, 54.4074),
    4: (28.6921, 6.3333, 1.2667, 4.18, 78.3845),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, 2.48433e-05, 4.04532e-08, -2.85972e-10),
}  # fmt: skip


def rows(d3, d7, d9, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (73.1567, 4.307, 1.48749),  # 1
        (-39.1087, 1.393, 1.84666),
        (-64.5503, d3, None),
        (-46.5542, 1.013, 1.8042),
        (21.4634, 0.887, None),  # 5
        (19.8299, 3.42, 1.76182),
        (-73.267, d7, None),
        (-22.7369, 1.013, 1.7725),
        (436.3215, d9, None),
        (0.0, 1.773, None),  # 10
        (39.1568, 3.8, 1.48749),
        (-14.4724, 1.013, 1.84666),
        (-25.6533, 0.633, None),
        (60.5646, 2.533, 1.5145),
        (-24.9534, d15, None),  # 15
        (-295.5822, 3.42, 1.72825),
        (-27.708, 0.76, None),
        (-57.5935, 1.267, 1.8042),
        (126.6667, 5.827, None),
        (-15.445, 1.52, 1.8042),  # 20
        (-89.3643, d21, None),  # 21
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
