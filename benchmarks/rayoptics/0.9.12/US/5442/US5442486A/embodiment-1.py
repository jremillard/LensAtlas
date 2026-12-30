"""Zoom lens, 19 elements, 799.9996 to 1200 mm, f/4 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14, d17, d24, d32, d34
    1: (196.5594, 24.82, 51.7644, 43.2728, 30.0, 134.8937),
    2: (196.5594, 24.82, 58.1784, 20.429, 46.4299, 134.8937),
    3: (196.5594, 24.82, 63.5223, 1.7267, 59.7882, 134.8937),
}


def rows(d8, d14, d17, d24, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (709.7, 17.0, 1.49782),  # 1
        (-1279.405, 1.0, None),
        (398.378, 24.0, 1.49782),
        (-676.2, 7.6, None),
        (-616.347, 8.0, 1.7495),  # 5
        (854.347, 2.0, None),
        (285.133, 18.0, 1.49782),
        (2286.353, d8, None),
        (-2232.426, 8.0, 1.7847),
        (-269.584, 4.0, 1.6516),  # 10
        (211.055, 12.8, None),
        (766.146, 8.0, 1.60342),
        (-182.948, 3.5, 1.6516),
        (145.091, d14, None),
        (235.889, 2.9, 1.7495),  # 15
        (154.083, 11.0, 1.49782),
        (-158.414, d17, None),
        (156.127, 7.0, 1.74077),
        (-127.239, 2.0, 1.713),
        (89.694, 6.3, None),  # 20
        (-105.06, 2.5, 1.6968),
        (172.585, 1.5, None),
        (96.524, 4.0, 1.60342),
        (115.032, d24, None),
        (131.911, 11.7, 1.48749),  # 25
        (-87.486, 0.35, None),
        (187.653, 5.6, 1.48749),
        (-505.669, 4.2, None),
        (-89.875, 3.55, 1.7495),
        (203.711, 7.45, 1.65844),  # 30
        (-152.769, 60.0, None),
        (0.0, d32, None),
        (0.0, 2.0, 1.5168),
        (0.0, d34, None),  # 34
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
