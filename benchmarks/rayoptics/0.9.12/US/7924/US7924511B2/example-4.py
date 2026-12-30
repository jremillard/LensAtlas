"""Camera lens, 9 elements, 86 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d18
    1: (1e10, 15.10219, 38.068241),
    2: (731.5216, 4.28681, 48.878241),
}


def rows(d7, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (47.1005, 11.2, 1.603),  # 1
        (389.6297, 0.1, None),
        (43.205, 7.6, 1.804),
        (64.2685, 4.23, None),
        (193.6555, 2.3, 1.6727),  # 5
        (28.1335, 10.7, None),
        (0.0, d7, None),
        (51.1641, 3.6, 1.7725),
        (-1655.5923, 3.3, None),
        (-46.105, 1.5, 1.58144),  # 10
        (49.806, 6.0, None),
        (-44.6366, 1.4, 1.58144),
        (62.8163, 7.3, 1.7725),
        (-38.9308, 0.1, None),
        (93.9046, 3.4, 1.6968),  # 15
        (-187.3176, 2.29, None),
        (-57.0412, 2.0, 1.7725),
        (-59.6536, d18, None),  # 18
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
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
