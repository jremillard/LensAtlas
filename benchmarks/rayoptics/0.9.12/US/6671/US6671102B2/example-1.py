"""Wide-angle projection lens, 21.3 mm, F/1.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (45.273, 2.2, 1.812),  # 1
    (26.541, 2.93, None),
    (36.33, 6.91, 1.839),
    (16212.03, 0.58, None),
    (41.354, 1.55, 1.605),  # 5
    (14.567, 7.79, None),
    (-31.099, 1.2, 1.489),
    (29.545, 3.45, None),
    (63.761, 7.86, 1.839),
    (-46.435, 12.25, None),  # 10
    (29.008, 6.69, 1.699),
    (-41.829, 0.1, None),
    (60.779, 1.2, 1.573),
    (19.043, 6.91, None),
    (-15.709, 1.05, 1.812),  # 15
    (33.183, 7.62, 1.518),
    (-20.758, 0.2, None),
    (-279.17, 3.52, 1.661),
    (-35.717, 0.1, None),
    (42.723, 6.14, 1.705),  # 20
    (-77.679, 3.69, None),
    (0.0, 25.61, 1.518),
    (0.0, 0.09, None),
    (0.0, 0.23, 1.763),
    (0.0, 0.09, None),  # 25
    (0.0, 0.5, 1.542),
    (0.0, 0.09, None),
    (0.0, 0.37, 1.462),
    (0.0, 5.115602, None),  # 29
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
