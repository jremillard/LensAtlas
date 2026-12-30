"""Camera lens, 9 elements, 34.15 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d17
    1: (1.0, 38.507501),
    2: (12.56, 38.506657),
    3: (24.1, 38.504012),
}


def rows(d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (29.624, 3.2, 1.80518),  # 1
        (51.745, 0.2, None),
        (26.745, 1.64, 1.7859),
        (11.186, 12.09, None),
        (41.624, 5.91, 1.7725),  # 5
        (-14.298, 1.3, 1.54814),
        (74.774, 8.82, None),
        (-24.755, 1.2, 1.7226),
        (63.11, 0.91, None),
        (-78.86, 3.11, 1.61999),  # 10
        (-18.95, 0.2, None),
        (45.226, 3.27, 1.741),
        (-45.226, d13, None),
        (-270.253, 1.2, 1.7725),
        (38.311, 0.5, None),  # 15
        (60.87, 2.85, 1.54814),
        (-60.87, d17, None),  # 17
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
