"""Camera lens, 9 elements, 30.9 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d17
    1: (1.0, 37.01065),
    2: (12.32, 37.011496),
    3: (23.64, 37.007836),
}


def rows(d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (33.912, 2.74, 1.80518),  # 1
        (59.633, 0.26, None),
        (30.134, 1.6, 1.7725),
        (11.406, 12.63, None),
        (42.9, 5.49, 1.72),  # 5
        (-13.9, 1.3, 1.53172),
        (1020.662, 9.35, None),
        (-28.995, 1.27, 1.80518),
        (52.842, 1.26, None),
        (-80.026, 2.96, 1.6968),  # 10
        (-22.49, 0.2, None),
        (50.63, 3.36, 1.7725),
        (-37.78, d13, None),
        (156.0, 1.2, 1.72),
        (32.2, 0.77, None),  # 15
        (51.0, 2.5, 1.53172),
        (-170.4, d17, None),  # 17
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
