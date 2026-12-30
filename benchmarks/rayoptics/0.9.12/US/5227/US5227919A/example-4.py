"""Projection zoom lens, 11 elements, 140.01 to 259.99 mm, f/3.9 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d14, d20
    1: (6.23, 37.7, 23.36, 185.4972),
    2: (20.52, 21.29, 15.87, 195.1096),
    3: (30.04, 2.99, 7.55, 212.2095),
}


def rows(d3, d8, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (91.696, 3.2, 1.81265),  # 1
        (50.219, 12.79, 1.62689),
        (-590.691, d3, None),
        (-706.949, 2.2, 1.71615),
        (72.496, 3.93, None),  # 5
        (-224.446, 2.2, 1.60548),
        (46.077, 4.87, 1.85501),
        (119.532, d8, None),
        (162.095, 3.81, 1.69979),
        (-333.989, 0.2, None),  # 10
        (83.83, 5.42, 1.71615),
        (208.463, 4.39, None),
        (-73.865, 2.5, 1.76859),
        (-944.471, d14, None),
        (290.201, 2.5, 1.85501),  # 15
        (148.542, 2.73, None),
        (-382.859, 4.13, 1.69979),
        (-93.367, 0.2, None),
        (-607.675, 4.47, 1.69979),
        (-99.475, d20, None),  # 20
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
