"""Camera lens, 10 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (3.7193, 0.0972, 1.6),  # 1
    (0.9414, 0.2754, None),
    (2.7507, 0.1441, 1.6727),
    (-6.7893, 0.07, None),
    (0.9556, 0.0959, 1.666),  # 5
    (0.494, 0.3309, None),
    (1.1975, 0.05872, 1.72),
    (4.8112, 0.056, None),
    (12.8403, 0.2003, 1.72),
    (-0.5629, 0.1612, 1.5569),  # 10
    (-2.1787, 0.1164, None),
    (-1.3579, 0.1097, 1.62),
    (-0.8693, 0.0861, None),
    (-0.7301, 0.1064, 1.8051),
    (2.3288, 0.0855, None),  # 15
    (-1.427, 0.1007, 1.757),
    (-0.7319, 0.0067, None),
    (3.6906, 0.18, 1.705),
    (-1.2175, 1.31, None),  # 19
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
