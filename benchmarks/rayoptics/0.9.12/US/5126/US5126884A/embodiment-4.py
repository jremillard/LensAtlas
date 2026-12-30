"""Zoom lens, 11 elements, 30.901 to 68.003 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d20
    1: (8.8777, 10.064358),
    2: (3.9392, 31.171677),
    3: (2.2035, 47.523898),
}


def rows(d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (45.942, 1.5, 1.79668),  # 1
        (12.121, 2.8, None),
        (17.657, 4.8, 1.65128),
        (-101.245, 2.5, None),
        (-21.118, 4.2, 1.79631),  # 5
        (-26.655, 1.3, None),
        (58.248, 1.0, 1.79631),
        (9.148, 5.2, 1.58267),
        (-74.531, 1.2, None),
        (52.213, 4.6, 1.48749),  # 10
        (-10.095, 2.0, 1.80518),
        (-13.358, 2.38, None),
        (-64.953, 1.2, 1.5186),
        (-36.663, d14, None),
        (-39.202, 2.46, 1.79631),  # 15
        (-15.799, 1.76, None),
        (-15.013, 1.1, 1.713),
        (-81.968, 3.23, None),
        (-12.345, 2.08, 1.713),
        (-60.583, d20, None),  # 20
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
