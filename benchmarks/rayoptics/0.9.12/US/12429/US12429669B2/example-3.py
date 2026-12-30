"""Wide-angle lens, 11 elements, 2.97 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.15  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (30.885, 1.9, 2.001),  # 1
    (11.891, 11.21, None),
    (-97.37, 1.05, 1.90043),
    (16.258, 15.0, None),
    (-22.903, 0.85, 1.8515),  # 5
    (24.855, 1.5, None),
    (47.604, 3.57, 1.76182),
    (-17.939, 13.34, None),
    (0.0, 11.37, 2.00069),
    (0.0, 1.58, None),  # 10
    (70.039, 1.0, 1.7725),
    (12.185, 4.46, 1.51823),
    (-13.095, 3.05, None),
    (-11.269, 1.0, 1.90043),
    (-13.285, 2.0, None),  # 15
    (0.0, 2.15, None),
    (0.0, 11.37, 2.00069),
    (0.0, 2.69, None),
    (25.771, 3.25, 1.51633),
    (108.049, 3.48, None),  # 20
    (12.93, 2.74, 1.51742),
    (-37.831, 0.66, None),
    (48.898, 0.75, 2.001),
    (7.227, 4.57, 1.48749),
    (-27.691, 13.5, None),  # 25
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
out["bf"] = focus(lens)
print(json.dumps(out))
