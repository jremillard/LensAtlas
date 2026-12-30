"""Endoscope zoom objective, 8 elements, 1.04 to 1.47 mm, f/5.7 to 7.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.052  # no value depends on it

POSITIONS = {  # d6, d12
    1: (1.38, 0.143),
    2: (0.028, 1.495),
}


def rows(d6, d12):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.376, 1.883),  # 1
        (1.359, 0.397, None),
        (-44.859, 0.381, 1.62041),
        (-5.196, 0.188, None),
        (-1.552, 0.984, 1.84666),  # 5
        (-1.863, d6, None),
        (0.0, 0.124, None),
        (1.905, 0.839, 1.83481),
        (2.912, 0.202, None),
        (10.082, 0.282, 1.84666),  # 10
        (1.54, 0.547, 1.6968),
        (-2.638, d12, None),
        (2.128, 0.282, 1.92286),
        (1.339, 0.34, None),
        (1.962, 0.566, 1.7725),  # 15
        (13.264, 0.62, None),
        (0.0, 0.939, 1.51407),
        (0.0, 0.282, 1.51),
        (0.0, 0.049, None),  # 19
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
