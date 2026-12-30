"""Camera lens, 8 elements, 51.6 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d14, d16
    1: (1e10, 4.55, 1.0, 1.0, 40.955832),
    2: (74.828778, 10.6, 12.46, 37.54, 39.832228),
}


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-531.25, 2.23, 1.72),  # 1
        (-61.75, 0.15, None),
        (22.0, 3.04, 1.7859),
        (78.06, 1.05, None),
        (-137.25, 1.19, 1.60342),  # 5
        (19.0, d6, None),
        (0.0, 4.05, None),
        (-16.21, 1.62, 1.69895),
        (-85.24, 3.71, 1.7725),
        (-19.66, 0.15, None),  # 10
        (-139.17, 2.52, 1.7725),
        (-40.93, d12, None),
        (346.13, 2.53, 1.48749),
        (-120.56, d14, None),
        (58.13, 1.82, 1.51633),  # 15
        (40.9, d16, None),  # 16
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
