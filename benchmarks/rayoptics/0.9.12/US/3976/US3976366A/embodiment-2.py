"""Wide-angle lens, 9 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (402.74, 21.86, 1.72),  # 1
    (897.45, 0.55, None),
    (170.35, 8.2, 1.618),
    (74.51, 27.32, None),
    (132.12, 6.56, 1.713),  # 5
    (71.9, 16.39, None),
    (120.35, 5.46, 1.713),
    (62.65, 13.66, None),
    (218.55, 30.0, 1.5927),
    (-278.53, 0.82, None),  # 10
    (436.34, 56.01, 1.5927),
    (-99.36, 8.74, None),
    (-105.49, 40.77, 1.80518),
    (242.14, 2.73, None),
    (1535.19, 9.13, 1.618),  # 15
    (-95.99, 0.82, None),
    (-852.91, 15.57, 1.64),
    (-108.58, 202.192412, None),  # 18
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
