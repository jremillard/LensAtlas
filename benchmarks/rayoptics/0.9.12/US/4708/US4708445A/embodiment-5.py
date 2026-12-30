"""Camera lens, 9 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d4, d17
    1: (1e10, 0.0019, 0.818573),
    2: (2.38057, 0.11, 1.323535),
}


def rows(d4, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (0.9538, 0.0393, 1.68893),  # 1
        (0.6422, 0.0447, None),
        (7.2925, 0.063, 1.713),
        (-1.4902, d4, None),
        (0.4926, 0.1262, 1.7725),  # 5
        (1.004, 0.0276, None),
        (-14.2218, 0.022, 1.58144),
        (0.579, 0.2027, None),
        (-0.344, 0.0214, 1.6825),
        (-0.7648, 0.1066, 1.72),  # 10
        (-0.4948, 0.0019, None),
        (-0.8132, 0.0441, 1.7725),
        (-0.4937, 0.0019, None),
        (2.0835, 0.0778, 1.7725),
        (-0.6346, 0.0097, None),  # 15
        (-0.5772, 0.0253, 1.7552),
        (-3.3894, d17, None),  # 17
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
