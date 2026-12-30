"""Camera lens, 10 elements, 294 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d14, d19
    1: (1e10, 3.9816, 16.8403, 72.915695),
    2: (2423.7514, 14.8725, 5.9493, 72.917874),
}


def rows(d9, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (156.233, 12.2, 1.49782),  # 1
        (-1806.226, 0.1, None),
        (98.943, 19.3, 1.49782),
        (-385.6, 0.78, None),
        (-403.319, 4.6, 1.7495),  # 5
        (301.384, 39.94, None),
        (83.928, 3.1, 1.76684),
        (45.936, 12.5, 1.4645),
        (220.022, d9, None),
        (161.322, 8.4, 1.6727),  # 10
        (-90.593, 2.3, 1.50137),
        (62.128, 6.31, None),
        (-104.466, 2.3, 1.58267),
        (66.096, d14, None),
        (112.382, 8.2, 1.53172),  # 15
        (-64.652, 2.2, 1.80384),
        (-98.465, 40.4, None),
        (0.0, 2.0, 1.5168),
        (0.0, d19, None),  # 19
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
