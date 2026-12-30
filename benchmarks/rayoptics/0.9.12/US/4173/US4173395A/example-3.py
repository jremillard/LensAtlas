"""Wide-angle lens, 9 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (337.75, 4.73, 1.6228),  # 1
    (84.69, 9.82, None),
    (205.1, 10.79, 1.62041),
    (-474.77, 8.93, None),
    (60.119, 4.29, 1.67003),  # 5
    (37.498, 12.95, None),
    (-436.1, 59.36, 1.60311),
    (-147.118, 0.18, None),
    (76.025, 5.98, 1.80518),
    (262.36, 9.54, None),  # 10
    (2040.42, 14.82, 1.80518),
    (74.47, 4.39, None),
    (-112.54, 4.2, 1.7725),
    (-58.937, 0.18, None),
    (-152.35, 4.46, 1.64769),  # 15
    (68.328, 11.43, 1.726),
    (-91.502, 135.94, None),  # 17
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
