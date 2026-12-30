"""Wide-angle lens, 9 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (232.77, 4.74, 1.6228),  # 1
    (79.985, 10.73, None),
    (240.46, 10.39, 1.62041),
    (-452.66, 6.98, None),
    (47.913, 4.29, 1.67003),  # 5
    (32.783, 13.68, None),
    (-265.06, 42.07, 1.60881),
    (-156.27, 0.18, None),
    (78.02, 4.85, 1.80518),
    (229.25, 5.97, None),  # 10
    (961.07, 25.0, 1.80518),
    (78.88, 4.4, None),
    (-148.96, 5.37, 1.816),
    (-52.33, 0.18, None),
    (-103.47, 4.47, 1.64769),  # 15
    (64.743, 11.09, 1.755),
    (-110.345, 129.59, None),  # 17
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
