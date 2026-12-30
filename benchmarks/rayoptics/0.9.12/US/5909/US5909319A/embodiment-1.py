"""Telephoto lens, 16 elements, 180 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d11, d15
    1: (1e10, 6.128, 3.4536, 40.4919),
    2: (431.7921, 14.5541, 11.8796, 23.6399),
    3: (241.9518, 35.1934, 3.4536, 11.4266),
}


def rows(d8, d11, d15):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (214.868, 2.25, 1.80454),  # 1
        (77.049, 6.3, 1.49782),
        (-182.0, 0.25, None),
        (64.98, 5.4, 1.49782),
        (293.751, 5.85, None),  # 5
        (71.6, 2.8, 1.79631),
        (35.73, 7.9, 1.603),
        (-16111.269, d8, None),
        (227.315, 1.8, 1.62041),
        (28.26, 4.5, 1.80411),  # 10
        (59.151, d11, None),
        (-113.4, 1.35, 1.80411),
        (125.0, 3.95, 1.79504),
        (-59.4, 1.55, 1.64),
        (44.459, d15, None),  # 15
        (773.484, 1.8, 1.72825),
        (77.188, 5.5, 1.62041),
        (-53.662, 31.1, None),
        (-70.0, 2.3, 1.744),
        (-296.726, 2.3, None),  # 20
        (77.368, 2.5, 1.50137),
        (49.882, 6.2, None),
        (58.677, 6.0, 1.54739),
        (-87.17, 1.8, None),
        (-100.0, 2.0, 1.54814),  # 25
        (506.86, 53.152087, None),  # 26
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
