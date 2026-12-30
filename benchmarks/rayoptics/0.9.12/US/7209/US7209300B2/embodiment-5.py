"""Camera lens, 10 elements, 8.24 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.41  # no value depends on it
DISTANCE = 252.125  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (61.901, 1.5, 1.7725),  # 1
    (13.205, 4.26, None),
    (121.803, 4.8, 1.84666),
    (-36.864, 2.73, None),
    (38.333, 1.75, 1.816),  # 5
    (9.763, 5.68, None),
    (19.658, 1.0, 1.84666),
    (10.795, 6.3, 1.72),
    (-15.071, 8.17, None),
    (-7.664, 1.0, 1.6727),  # 10
    (-179.325, 6.49, 1.7725),
    (-12.053, 0.1, None),
    (192.826, 1.0, 1.84666),
    (17.71, 1.08, None),
    (77.386, 3.35, 1.618),  # 15
    (-21.137, 0.1, None),
    (16.978, 5.08, 1.7725),
    (-132.89, 1.5, None),
    (0.0, 0.75, 1.51633),
    (0.0, 9.807701, None),  # 20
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
