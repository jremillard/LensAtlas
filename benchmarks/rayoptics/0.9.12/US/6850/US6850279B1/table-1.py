"""Folded flat camera lens, 4 mm, 63 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.2  # no value depends on it
DISTANCE = 1031.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (69.82798, 0.62491, 1.5725),  # 1
    (3.08561, 5.58338, None),
    (14.03706, 2.20607, 1.589),
    (-5.85567, 0.27864, None),
    (2.89064, 0.67185, 1.54739),  # 5
    (20.0553, 0.05665, None),
    (0.0, 0.17353, None),
    (-16.94942, 0.62243, 1.63636),
    (2.89336, 0.19691, None),
    (9.22677, 1.10781, 1.7552),  # 10
    (2.9943, 0.7747, 1.6516),
    (-7.23099, 5.60296, None),  # 12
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
