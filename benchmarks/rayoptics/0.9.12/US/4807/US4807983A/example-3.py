"""Camera lens, 8 elements, 51 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d14, d16
    1: (1e10, 6.05, 0.88, 4.15, 38.197229),
    2: (76.297351, 7.43, 30.83, 18.71, 35.192725),
}


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (210.99, 2.2, 1.72),  # 1
        (-81.05, 0.15, None),
        (22.26, 2.85, 1.7859),
        (64.33, 0.99, None),
        (-365.0, 1.46, 1.60342),  # 5
        (17.73, d6, None),
        (0.0, 3.0, None),
        (-15.38, 2.52, 1.68893),
        (-192.63, 3.5, 1.713),
        (-19.8, 0.15, None),  # 10
        (230.27, 2.98, 1.7725),
        (-38.91, d12, None),
        (98.76, 1.6, 1.51633),
        (33.67, d14, None),
        (57.93, 2.5, 1.48749),  # 15
        (197.1, d16, None),  # 16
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
