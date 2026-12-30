"""Zoom lens, 10 elements, 38.807 to 110.54 mm, f/4.1 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d9, d13, d19
    1: (2.1349, 4.0186, 3.0139, 15.6978, 9.367093),
    2: (16.3256, 1.507, 5.5256, 1.5071, 52.18304),
}


def rows(d3, d7, d9, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (46.1529, 3.767, 1.5186),  # 1
        (-42.3759, 1.507, 1.86074),
        (-74.51, d3, None),
        (-20.8372, 1.256, 1.77279),
        (22.4232, 1.256, None),  # 5
        (21.2435, 1.884, 1.86074),
        (72.018, d7, None),
        (177.2496, 1.758, 1.5186),
        (-24.1704, d9, None),
        (0.0, 1.884, None),  # 10
        (36.178, 3.516, 1.5168),
        (-11.4427, 1.256, 1.80518),
        (-21.5337, d13, None),
        (-315.6313, 2.888, 1.80518),
        (-30.6587, 0.782, None),  # 15
        (-86.566, 1.381, 1.84042),
        (120.3806, 4.867, None),
        (-15.5225, 1.507, 1.77279),
        (-185.4644, d19, None),  # 19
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
print(json.dumps(out))
