"""Zoom lens, 18 elements, 200 to 600 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d16, d21, d24, d31
    1: (22.093, 0.324, 74.459, 9.465, 119.647026),
    2: (23.093, 37.128, 39.072, 8.048, 119.639639),
    3: (23.093, 49.173, 4.518, 30.556, 119.639479),
}


def rows(d11, d16, d21, d24, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (250.282, 13.5, 1.49782),  # 1
        (-665.781, 0.4, None),
        (112.729, 5.5, 1.75692),
        (77.5, 20.0, 1.49782),
        (306.318, 54.725, None),  # 5
        (-1239.253, 3.1, 1.713),
        (126.042, 5.9, None),
        (-560.767, 3.1, 1.74443),
        (137.077, 1.35, None),
        (129.944, 6.5, 1.68893),  # 10
        (-1115.385, d11, None),
        (243.331, 5.0, 1.62041),
        (-713.457, 0.2, None),
        (182.229, 3.1, 1.7495),
        (104.0, 7.7, 1.5186),  # 15
        (-405.171, d16, None),
        (7425.119, 2.1, 1.64),
        (69.01, 4.95, None),
        (-76.181, 2.1, 1.713),
        (64.0, 4.0, 1.86074),  # 20
        (306.154, d21, None),
        (203.3, 7.2, 1.62041),
        (-49.5, 2.4, 1.75692),
        (-126.094, d24, None),
        (68.85, 4.7, 1.5186),  # 25
        (132.997, 53.5, None),
        (120.513, 4.8, 1.54739),
        (-138.869, 15.1, None),
        (-62.782, 2.3, 1.79668),
        (96.998, 5.0, 1.51454),  # 30
        (-88.457, d31, None),  # 31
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
