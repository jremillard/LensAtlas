"""Endoscope objective, 7 elements, 1 to 1.045 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d4, d10, d13
    1: (9.0, 0.5856, 0.2163, 1.2876),
    2: (0.8, 0.2611, 0.5409, 1.2876),
}


def rows(d4, d10, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3021, 1.883),  # 1
        (0.9265, 0.3879, None),
        (0.0, 0.1492, 1.52287),
        (0.0, d4, None),
        (2.4685, 0.3357, 1.801),  # 5
        (-2.4685, 0.2914, None),
        (0.0, 0.2984, 1.514),
        (0.0, 0.317, None),
        (0.0, 0.3916, 1.744),
        (-0.8146, d10, None),  # 10
        (-0.5602, 0.2238, 1.7552),
        (0.0, 0.5595, 1.755),
        (-1.1197, d13, None),  # 13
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
