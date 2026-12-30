"""Zoom projection lens for liquid crystal projectors, 49.77 mm setting, f/3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 4300.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (183.12, 5.11, 1.806),  # 1
    (-1022.77, 2.31, None),
    (126.24, 2.4, 1.806),
    (31.25, 9.83, None),
    (29.88, 4.31, 1.80554),  # 5
    (34.58, 17.92, None),
    (-66.96, 2.0, 1.5953),
    (38.61, 0.75, None),
    (44.24, 6.09, 1.8055),
    (-282.39, 38.09, None),  # 10
    (63.16, 4.18, 1.66524),
    (-165.95, 34.27, None),
    (-34.49, 6.68, 1.76107),
    (146.96, 7.73, 1.63022),
    (-56.93, 8.95, None),  # 15
    (678.37, 2.2, 1.80529),
    (93.77, 4.01, None),
    (-2417.1, 6.61, 1.54296),
    (-69.84, 0.2, None),
    (88.59, 9.51, 1.72492),  # 20
    (-142.63, 1.5, None),
    (0.0, 45.0, 1.5168),
    (0.0, 10.0, None),
    (0.0, 35.0, 1.71736),
    (0.0, 8.0, None),  # 25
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
out["bf"] = focus(lens)
out["f1"] = None  # this program cannot calculate it
out["f2"] = None  # this program cannot calculate it
out["f3"] = None  # this program cannot calculate it
print(json.dumps(out))
