"""Relay lens that steadies the picture, 1.25 times, f/2, table 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 17.999  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-83.104, 6.0, 1.7725),  # 1
    (-22.421, 1.685, None),
    (18.093, 5.828, 1.713),
    (-96.384, 4.38, None),
    (-25.186, 3.5, 1.84666),  # 5
    (18.778, 14.307, None),
    (-188.045, 6.3, 1.734),
    (-26.489, 2.0, None),
    (33.111, 7.875, 1.734),
    (235.056, 17.884, None),  # 10
    (-23.472, 4.375, 1.84666),
    (31.483, 5.475, None),
    (120.48, 7.285, 1.713),
    (-22.616, 2.106, None),
    (28.026, 7.5, 1.7725),  # 15
    (103.88, 5.0, None),
    (0.0, 3.5, 1.51633),
    (0.0, 15.18996, None),  # 18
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
