"""Zoom lens, 11 elements, 38.81 to 183.37 mm, f/3.88 to 11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d9, d15, d21
    1: (1.507, 2.929, 4.6059, 19.9499, 7.927123),
    2: (13.7188, 4.2541, 3.2808, 11.5156, 28.752808),
    3: (22.8284, 5.3555, 2.1794, 6.7485, 52.137893),
    4: (28.1015, 6.2791, 1.2558, 3.893, 76.462165),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 1.41918e-05, -3.06586e-08, 5.44479e-10),
}  # fmt: skip


def rows(d3, d7, d9, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (76.4846, 4.27, 1.48749),  # 1
        (-37.9065, 1.381, 1.84666),
        (-62.8064, d3, None),
        (-38.7725, 1.0, 1.835),
        (25.8577, 1.0, None),  # 5
        (21.8269, 3.767, 1.76182),
        (-50.9382, d7, None),
        (-21.0028, 1.0, 1.8042),
        (305.688, d9, None),
        (0.0, 1.758, None),  # 10
        (59.6582, 2.512, 1.5145),
        (-24.2827, 1.381, None),
        (44.8563, 3.767, 1.48749),
        (-14.7566, 1.0, 1.84666),
        (-23.6485, d15, None),  # 15
        (-409.2955, 3.391, 1.7552),
        (-30.3185, 0.984, None),
        (-84.3775, 1.256, 1.835),
        (88.838, 5.729, None),
        (-15.2948, 1.507, 1.8042),  # 20
        (-84.9742, d21, None),  # 21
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
