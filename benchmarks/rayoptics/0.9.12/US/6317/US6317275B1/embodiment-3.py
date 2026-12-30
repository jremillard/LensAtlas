"""Camera lens, 8 elements, 148.5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d11
    1: (1e10, 9.81, 20.81),
    2: (6022.2, 12.27, 18.35),
    3: (1201.0, 23.47, 7.15),
}


def rows(d8, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (162.221, 5.74, 1.62041),  # 1
        (2466.331, 0.2, None),
        (61.201, 8.19, 1.618),
        (192.485, 0.2, None),
        (39.808, 8.99, 1.618),  # 5
        (137.613, 0.3, None),
        (158.446, 3.45, 1.64769),
        (29.868, d8, None),
        (1802.167, 2.38, 1.80518),
        (-459.541, 3.0, 1.55149),  # 10
        (51.492, d11, None),
        (-73.805, 7.0, 1.48749),
        (-59.292, 16.08, None),
        (73.208, 5.0, 1.48749),
        (603.553, 67.676634, None),  # 15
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
