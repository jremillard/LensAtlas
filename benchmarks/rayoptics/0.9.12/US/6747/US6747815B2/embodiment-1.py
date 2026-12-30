"""Camera lens, 17 elements, 8.28 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.41  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (46.86, 2.01, 1.8348),  # 1
    (26.06, 6.11, None),
    (95.63, 1.9, 1.804),
    (38.07, 3.77, None),
    (-21696.15, 1.8, 1.80609),  # 5
    (80.23, 4.81, None),
    (-82.3, 5.05, 1.80439),
    (-34.28, 6.67, None),
    (-445.23, 1.69, 1.497),
    (35.7, 12.1, None),  # 10
    (741.58, 8.08, 1.54814),
    (-16.76, 2.13, 1.497),
    (-70.68, 20.76, None),
    (-29.27, 1.5, 1.8348),
    (20.48, 6.19, 1.6727),  # 15
    (-40.17, 8.58, None),
    (0.0, 23.21, None),
    (81.82, 6.95, 1.48749),
    (-48.68, 0.47, None),
    (193.49, 1.88, 1.88299),  # 20
    (37.07, 6.93, 1.497),
    (-97.35, 0.99, None),
    (84.52, 1.9, 1.88299),
    (35.13, 6.33, 1.497),
    (-115.53, 0.12, None),  # 25
    (36.88, 5.6, 1.497),
    (-222.2, 5.0, None),
    (0.0, 33.0, 1.60859),
    (0.0, 13.2, 1.5168),
    (0.0, 5.499226, None),  # 30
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
