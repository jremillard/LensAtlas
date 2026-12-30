"""Zoom lens, 16 elements, 36.3 to 121.8 mm, f/4.7 to 6.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d17, d19, d30
    1: (406.743, 2.3, 20.505, 11.618, 55.9),
    2: (380.646, 28.42, 2.5, 3.5, 82.0),
}


def rows(d9, d17, d19, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (159.718, 3.5, 1.60342),  # 1
        (63.584, 1.956, None),
        (67.0, 11.3, 1.618),
        (-722.505, 0.25, None),
        (77.216, 2.85, 1.80518),  # 5
        (48.651, 8.2, 1.48749),
        (143.202, 0.2, None),
        (45.47, 7.9, 1.618),
        (194.955, d9, None),
        (-1608.176, 1.5, 1.7725),  # 10
        (15.0, 1.333, None),
        (31.514, 1.45, 1.6968),
        (20.769, 2.223, None),
        (-42.3, 1.4, 1.6968),
        (73.875, 0.1, None),  # 15
        (26.65, 2.7, 1.80518),
        (-725.128, d17, None),
        (45.821, 1.7, 1.6968),
        (125.182, d19, None),
        (19.823, 2.4, 1.6968),  # 20
        (47.326, 2.834, None),
        (-25.362, 1.4, 1.53172),
        (-45.096, 3.776, None),
        (106.198, 1.5, 1.834),
        (17.35, 8.5, 1.48749),  # 25
        (-17.35, 4.162, None),
        (-15.6, 1.5, 1.8061),
        (-26.112, 0.1, None),
        (46.238, 3.2, 1.54814),
        (-184.648, d30, None),  # 30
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
lens = build(table, distance=distance)
out["m_1"] = abs(magnification(lens))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
