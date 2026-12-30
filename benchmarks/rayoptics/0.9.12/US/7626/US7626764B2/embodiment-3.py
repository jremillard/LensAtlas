"""Projection lens, four elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 884.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (25.14608, 12.8, 1.651597),  # 1
    (34.77398, 14.76302, None),
    (0.0, 9.944934, None),
    (-13.71061, 9.668122, 1.784696),
    (-22.50503, 1.3, None),  # 5
    (0.0, 9.698434, 1.62041),
    (-43.81694, 49.42549, None),
    (92.80003, 12.8, 1.743972),
    (0.0, 4.6, None),  # 9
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
radius, thickness, index = ROWS[7]
out["f4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)]))
print(json.dumps(out))
