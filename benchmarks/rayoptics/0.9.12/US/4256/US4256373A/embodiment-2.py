"""Fisheye lens, 8 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (6.9312, 0.1281, 1.713),  # 1
    (0.7342, 0.57, None),
    (1.1931, 0.0961, 1.618),
    (0.7488, 0.3202, None),
    (1.7392, 0.4163, 1.60342),  # 5
    (-0.8257, 0.0961, 1.61762),
    (-17.467, 0.0961, None),
    (0.0, 0.0897, 1.5186),
    (0.0, 0.1921, None),
    (-2.3002, 0.1665, 1.48749),  # 10
    (-1.1058, 0.0064, None),
    (-43.146, 0.064, 1.80518),
    (1.6206, 0.1921, 1.5168),
    (-1.7648, 0.0064, None),
    (2.9724, 0.2562, 1.48749),  # 15
    (-3.3007, 2.418556, None),  # 16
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
