"""Camera lens, 17 elements, 8.49 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.42  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (53.25, 2.0, 1.8348),  # 1
    (26.95, 5.33, None),
    (71.99, 1.9, 1.804),
    (39.18, 3.75, None),
    (2099.74, 1.8, 1.80609),  # 5
    (84.46, 4.19, None),
    (-103.98, 4.81, 1.80439),
    (-37.24, 7.0, None),
    (-558.12, 2.09, 1.497),
    (29.6, 8.78, None),  # 10
    (-335.02, 7.55, 1.54814),
    (-16.11, 1.57, 1.497),
    (-79.17, 23.87, None),
    (-31.17, 1.67, 1.8348),
    (22.37, 6.26, 1.6727),  # 15
    (-34.98, 8.16, None),
    (0.0, 23.31, None),
    (79.96, 8.72, 1.48749),
    (-49.51, 0.96, None),
    (207.36, 1.9, 1.88299),  # 20
    (35.63, 7.07, 1.497),
    (-96.13, 1.0, None),
    (103.08, 1.9, 1.88299),
    (38.77, 6.08, 1.497),
    (-104.45, 0.12, None),  # 25
    (35.85, 5.9, 1.497),
    (-234.14, 5.0, None),
    (0.0, 33.0, 1.60859),
    (0.0, 13.2, 1.5168),
    (0.0, 5.355565, None),  # 30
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf_air"] = None  # this program cannot calculate it
print(json.dumps(out))
