"""Printing zoom lens, 7 elements, 144.29 to 169.66 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d13
    1: (400.32, 8.513, 217.0873),
    2: (437.66, 22.42, 165.6876),
    3: (447.97, 33.844, 144.3741),
}


def rows(d4, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (61.422, 4.5, 1.62004),  # 1
        (112.367, 2.1, None),
        (-149.846, 2.0, 1.51742),
        (91.878, d4, None),
        (57.138, 5.0, 1.7352),  # 5
        (-465.376, 11.88, None),
        (43.294, 6.0, 1.62299),
        (-56.918, 1.5, 1.71736),
        (36.294, 31.71, None),
        (-27.792, 2.0, 1.58904),  # 10
        (-55.843, 1.0, None),
        (-97.712, 6.5, 1.72825),
        (-44.518, d13, None),  # 13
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
lens = build(table, distance=distance)
out["im_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["im_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["im_3"] = focus(lens)
print(json.dumps(out))
