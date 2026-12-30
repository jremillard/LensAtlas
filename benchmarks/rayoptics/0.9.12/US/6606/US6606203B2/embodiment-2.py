"""Zoom eyepiece for binoculars or telescopes, 6 elements, 10 to 20 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.5  # no value depends on it

POSITIONS = {  # d3, d7, d10
    1: (3.52, 31.85, -15.72),
    2: (12.43, 18.18, -10.96),
    3: (18.54, 5.47, -4.35),
}


def rows(d3, d7, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (-282.13, 1.07, 1.78471),  # 1
        (15.76, 8.6, 1.72),
        (-21.16, d3, None),
        (31.07, 8.6, 1.72),
        (-32.54, 2.15, None),  # 5
        (-23.22, 2.15, 1.71736),
        (-32.18, d7, None),
        (-78.89, 1.07, 1.62041),
        (13.01, 4.3, 1.78471),
        (25.66, d10, None),  # 10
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
