"""Zoom lens, 8 elements, 28.8 to 43.7 mm, f/3.6 to 5.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (13.3643, 4.36782),
    2: (8.1607, 13.86517),
    3: (3.3486, 27.191903),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (25.764, 1.4, 1.6172),  # 1
        (12.978, 7.5, None),
        (14.053, 2.9, 1.77279),
        (60.943, 2.0, None),
        (-17.855, 2.8, 1.80218),  # 5
        (12.454, 4.7, 1.5186),
        (-19.794, 0.2, None),
        (54.636, 2.2, 1.64),
        (-18.737, d9, None),
        (-240.704, 3.8, 1.79631),  # 10
        (-24.842, 2.0, None),
        (-19.268, 1.0, 1.80454),
        (114.664, 6.1, None),
        (-16.0, 1.2, 1.62041),
        (-22.304, d15, None),  # 15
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
