"""Macro lens, 9 elements, 121.03 to 105.93 mm, f/3.8 to 6.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d11, d17
    1: (1e10, 1.5, 2.5, 76.005997),
    2: (167.687, 24.65, 24.66, 96.833552),
}


def rows(d10, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (65.062, 5.42, 1.7859),  # 1
        (172.275, 5.23, None),
        (31.424, 5.51, 1.618),
        (53.142, 2.1, 1.53287),
        (20.068, 15.77, None),  # 5
        (7732.467, 3.67, 1.48749),
        (-44.02, 3.25, None),
        (-24.226, 4.0, 1.65165),
        (-561.977, 8.3, 1.736),
        (-28.393, d10, None),  # 10
        (0.0, d11, None),
        (362.574, 2.1, 1.78184),
        (62.188, 2.37, None),
        (624.291, 2.3, 1.52),
        (94.883, 16.43, None),  # 15
        (104.157, 5.0, 1.7859),
        (-304.447, d17, None),  # 17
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
