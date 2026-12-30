"""Camera lens, 10 elements, 8.24 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.41  # no value depends on it
DISTANCE = 252.251  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (35.883, 1.5, 1.804),  # 1
    (11.983, 4.77, None),
    (103.021, 2.86, 1.84666),
    (-44.561, 0.75, None),
    (56.033, 1.91, 1.7725),  # 5
    (11.249, 5.23, None),
    (30.793, 2.77, 1.80518),
    (10.823, 8.28, 1.8044),
    (-16.854, 8.84, None),
    (-8.411, 1.0, 1.64769),  # 10
    (12.738, 6.37, 1.7725),
    (-15.28, 0.1, None),
    (-215.261, 1.0, 1.84666),
    (18.113, 1.2, None),
    (112.47, 3.27, 1.7725),  # 15
    (-19.711, 0.1, None),
    (16.138, 3.53, 1.7725),
    (-164.421, 1.5, None),
    (0.0, 0.75, 1.51633),
    (0.0, 9.813857, None),  # 20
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
