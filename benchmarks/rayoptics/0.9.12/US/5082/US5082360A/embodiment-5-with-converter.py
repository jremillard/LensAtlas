"""Zoom lens, 13 elements, 70.0001 to 90.0011 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d24
    1: (4.096, 40.3052),
    2: (3.5168, 48.9369),
    3: (3.0662, 57.5709),
}


def rows(d14, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (49.763, 1.5, 1.79668),  # 1
        (12.223, 2.8, None),
        (17.804, 4.8, 1.65128),
        (-117.96, 2.5, None),
        (-20.603, 4.2, 1.79631),  # 5
        (-26.173, 1.3, None),
        (52.645, 1.0, 1.79631),
        (9.276, 5.2, 1.58267),
        (-69.394, 1.2, None),
        (51.684, 4.6, 1.48749),  # 10
        (-10.366, 2.0, 1.80518),
        (-13.798, 2.01, None),
        (-35.887, 1.2, 1.5186),
        (-25.338, d14, None),
        (-40.025, 2.5, 1.79631),  # 15
        (-15.07, 1.8, None),
        (-12.815, 1.1, 1.713),
        (-138.923, 3.2, None),
        (-13.816, 2.1, 1.713),
        (-49.714, 1.0, None),  # 20
        (25.211, 2.0, 1.59507),
        (-73.798, 0.2, None),
        (-128.098, 1.0, 1.86994),
        (28.052, d24, None),  # 24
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
