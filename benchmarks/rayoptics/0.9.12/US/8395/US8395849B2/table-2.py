"""Camera lens, 9 elements, 40 mm, f/3.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d14
    1: (1e10, 0.9999, 1.0),
    2: (79.767, 3.2879, 14.1),
    3: (37.887, 5.3436, 26.153),
}


def rows(d4, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-106.8278, 1.85, 1.744),  # 1
        (25.6391, 1.0, None),
        (95.5375, 2.6, 1.78472),
        (-127.7017, d4, None),
        (48.2706, 6.1, 1.7725),  # 5
        (-21.3213, 1.5, 1.54814),
        (-73.4809, 2.5, None),
        (0.0, 7.96, None),
        (-12.2937, 1.4, 1.74077),
        (6776.3938, 1.4, None),  # 10
        (-33.3157, 3.0, 1.6516),
        (-14.865, 0.24, None),
        (158762.6337, 3.5, 1.741),
        (-21.9061, d14, None),
        (73.6737, 1.6, 1.71999),  # 15
        (36.6378, 3.2, None),
        (-95.7156, 3.0, 1.60342),
        (-46.6605, 40.138022, None),  # 18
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
