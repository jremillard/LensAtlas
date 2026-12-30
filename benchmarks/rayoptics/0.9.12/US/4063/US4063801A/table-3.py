"""Telephoto lens, 6 elements, 250.8 to 276.06 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d8, d11
    1: (1e10, 59.72, 1.17, 108.6016),
    2: (4730.88, 61.72, 7.3, 100.4684),
}


def rows(d6, d8, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (184.499, 11.16, 1.618),  # 1
        (-201.838, 23.15, None),
        (-114.3, 5.2, 1.73),
        (3543.068, 46.49, None),
        (182.695, 7.88, 1.618),  # 5
        (-229.238, d6, None),
        (69.773, 1.72, 1.72342),
        (86.229, d8, None),
        (84.282, 3.0, 1.735),
        (-319.319, 1.0, 1.6935),  # 10
        (41.236, d11, None),  # 11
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
out["image"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_near"] = focus(lens)
print(json.dumps(out))
