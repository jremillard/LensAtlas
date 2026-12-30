"""Zoom lens with image stabilization, 9 elements, 36.1 to 55.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d19
    1: (7.4882, 9.4425),
    2: (1.5392, 27.6902),
}


def rows(d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (18.26, 3.3, 1.6516),  # 1
        (800.0, 1.82, None),
        (-42.088, 3.0, 1.79668),
        (12.222, 0.98, None),
        (13.71, 5.9, 1.58267),  # 5
        (2216.284, 0.3, None),
        (0.0, 2.0, None),
        (-65.0, 3.0, 1.6228),
        (-9.896, 1.7, 1.86074),
        (-15.299, 0.1, None),  # 10
        (23.067, 1.28, 1.6727),
        (62.243, 1.2, None),
        (0.0, d13, None),
        (-36.92, 2.7, 1.79504),
        (-17.224, 1.7, None),  # 15
        (-17.886, 1.2, 1.80384),
        (-36.726, 2.3, None),
        (-14.311, 1.3, 1.79668),
        (-77.53, d19, None),  # 19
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
