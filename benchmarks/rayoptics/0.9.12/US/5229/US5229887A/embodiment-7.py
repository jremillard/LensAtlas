"""Zoom lens, 9 elements, 36 to 102 mm, f/3.5 to 10.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (17.874, 1.012902),
    2: (9.099, 19.09355),
    3: (1.437, 63.82675),
}


def rows(d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (27.343, 2.4, 1.62374),  # 1
        (37.529, 3.1, None),
        (-25.763, 5.35, 1.80411),
        (-3027.536, 0.2, None),
        (23.686, 2.55, 1.79631),  # 5
        (12.077, 9.0, 1.53996),
        (-33.98, 0.2, None),
        (42.389, 1.9, 1.5168),
        (9484.102, 1.05, None),
        (0.0, 1.25, None),  # 10
        (228.224, 1.25, 1.50137),
        (-48.239, d12, None),
        (-33.349, 2.5, 1.80411),
        (-20.377, 2.7, None),
        (-22.978, 1.2, 1.78797),  # 15
        (-180.375, 6.5, None),
        (-14.675, 1.2, 1.62041),
        (-28.229, d18, None),  # 18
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
