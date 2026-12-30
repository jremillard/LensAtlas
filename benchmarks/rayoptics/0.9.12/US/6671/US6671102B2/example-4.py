"""Wide-angle projection lens, 21.9 mm, F/1.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (85.92, 5.37, 1.699),  # 1
    (-424.787, 0.3, None),
    (74.31, 1.7, 1.489),
    (17.132, 9.55, None),
    (-33.976, 1.25, 1.574),  # 5
    (33.018, 4.86, None),
    (152.349, 6.08, 1.839),
    (-48.861, 4.33, None),
    (80.815, 3.22, 1.839),
    (-127.457, 13.24, None),  # 10
    (30.306, 4.65, 1.699),
    (-52.536, 0.15, None),
    (54.818, 0.85, 1.768),
    (18.17, 7.64, None),
    (-14.986, 1.1, 1.854),  # 15
    (39.555, 7.65, 1.591),
    (-22.056, 0.26, None),
    (199.557, 5.19, 1.696),
    (-38.866, 0.1, None),
    (59.738, 4.99, 1.854),  # 20
    (-117.392, 3.14, None),
    (0.0, 26.32, 1.518),
    (0.0, 4.76, None),
    (0.0, 0.04932864, None),  # 24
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
print(json.dumps(out))
