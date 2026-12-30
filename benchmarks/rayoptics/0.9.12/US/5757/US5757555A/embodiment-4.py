"""Camera lens, 8 elements, 392 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d10
    1: (1e10, 76.26197, 26.4219),
    2: (3620.4208, 97.50104, 5.18283),
}


def rows(d6, d10):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (174.8065, 4.0, 1.79631),  # 1
        (130.7975, 8.0, 1.49782),
        (-1326.9075, 65.6, None),
        (68.3567, 2.9, 1.796681),
        (49.2108, 8.0, 1.49782),  # 5
        (105.2777, d6, None),
        (-81.8722, 4.0, 1.69911),
        (-63.2821, 8.6, None),
        (-67.0852, 3.0, 1.4645),
        (95.7616, d10, None),  # 10
        (0.0, 2.0, None),
        (235.1209, 5.0, 1.518601),
        (-62.7891, 3.9, 1.772789),
        (-96.5075, 161.593096, None),  # 14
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
