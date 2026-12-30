"""Wide-angle lens, 8 elements, 0.33 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.015  # no value depends on it

POSITIONS = {  # d15, d17
    1: (0.75, 0.05),
    2: (0.05, 0.75),
}


def rows(d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (3.323, 0.45, 1.883),  # 1
        (0.915, 0.907, None),
        (81.761, 0.3, 1.883),
        (1.343, 0.301, None),
        (0.0, 2.099, 1.883),  # 5
        (0.0, 0.05, None),
        (3.471, 0.586, 1.7847),
        (-0.674, 0.858, 1.883),
        (-1.953, 0.05, None),
        (0.0, 0.05, None),  # 10
        (2.358, 0.4, 1.9229),
        (0.571, 0.569, 1.5481),
        (-2.314, 0.1, None),
        (6.04, 0.6, 1.4387),
        (-0.891, d15, None),  # 15
        (-3.871, 0.4, 1.9229),
        (-2.786, d17, None),
        (0.0, 0.3, 1.5163),
        (0.0, 0.03, None),  # 19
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
print(json.dumps(out))
