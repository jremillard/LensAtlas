"""Zoom projection lens, 14 elements, 38.87 to 46.63 mm, f/2.4 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d13, d24, d30
    1: (10.4069, 25.0924, 3.58, 0.1533, 0.4946898),
    2: (3.8, 15.3404, 16.5894, 3.5056, 0.4409286),
}


def rows(d6, d10, d13, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (90.33, 1.4, 1.72825),  # 1
        (37.99, 5.26, None),
        (133.71, 1.2, 1.48749),
        (44.68, 10.87, None),
        (-46.3, 9.2, 1.69679),  # 5
        (-76.14, d6, None),
        (-198.07, 6.2, 1.83481),
        (-70.33, 0.1, None),
        (84.99, 4.51, 1.84666),
        (0.0, d10, None),  # 10
        (-221.92, 0.8, 1.60342),
        (40.53, 7.86, 1.72916),
        (-110.83, d13, None),
        (0.0, 11.58, None),
        (32.36, 4.07, 1.49699),  # 15
        (0.0, 0.1, None),
        (69.91, 4.48, 1.72916),
        (-41.27, 0.8, 1.76182),
        (24.55, 8.13, None),
        (-23.33, 0.8, 1.7552),  # 20
        (54.45, 7.45, 1.49699),
        (-30.77, 9.11, None),
        (0.0, 7.45, 1.84666),
        (-71.79, d24, None),
        (110.32, 6.02, 1.84666),  # 25
        (-110.32, 10.6, None),
        (0.0, 25.0, 1.5168),
        (0.0, 3.0, None),
        (0.0, 3.0, 1.48749),
        (0.0, d30, None),  # 30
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
