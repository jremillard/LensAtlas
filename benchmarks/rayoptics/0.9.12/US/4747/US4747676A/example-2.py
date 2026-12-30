"""Wide-angle lens, 7 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d14
    1: (1e10, 25.44, 101.22765),
    2: (2027.062017, 25.24, 106.451651),
}


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (87.887, 4.19, 1.62041),  # 1
        (41.957, 26.2, None),
        (-73.736, 4.97, 1.80518),
        (-125.579, 8.96, None),
        (-1075.784, 12.95, 1.6935),  # 5
        (-91.267, 3.58, None),
        (64.206, 11.12, 1.8061),
        (203.026, d8, None),
        (0.0, 3.01, 1.80518),
        (57.15, 3.71, None),  # 10
        (5869.878, 8.81, 1.63854),
        (-61.501, 0.26, None),
        (51.338, 7.19, 1.713),
        (57.606, d14, None),  # 14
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
radius, thickness, index = table[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (table[1][0], 0.0, None)]))
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
