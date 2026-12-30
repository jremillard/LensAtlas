"""Zoom lens, 13 elements, 72.1 to 204 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d23
    1: (1.83, 32.97, 16.2, 42.808147),
    2: (41.04, 1.32, 8.64, 43.121627),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (122.0, 4.5, 1.48749),  # 1
        (946.0, 0.15, None),
        (63.385, 2.7, 1.80518),
        (44.014, 9.3, 1.48749),
        (-1800.0, d5, None),  # 5
        (455.0, 1.6, 1.7725),
        (37.63, 4.8, None),
        (-40.196, 1.5, 1.72916),
        (40.196, 4.5, 1.80518),
        (-173.534, d10, None),  # 10
        (139.0, 5.8, 1.56873),
        (-34.964, 1.7, 1.80518),
        (-62.13, d13, None),
        (32.54, 4.7, 1.56873),
        (413.302, 2.0, None),  # 15
        (-175.741, 2.3, 1.80518),
        (1889.365, 36.82, None),
        (45.225, 3.4, 1.7552),
        (135.0, 4.7, None),
        (-24.47, 1.7, 1.834),  # 20
        (73.4, 0.25, None),
        (53.55, 5.8, 1.58921),
        (-45.225, d23, None),  # 23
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
