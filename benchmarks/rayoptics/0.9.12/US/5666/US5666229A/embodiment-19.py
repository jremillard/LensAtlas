"""Zoom lens, 10 elements, 38.796 to 110.533 mm, f/3.9 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d8, d12, d18
    1: (2.6847, 5.9634, 1.2558, 14.0707, 9.505905),
    2: (15.2484, 1.507, 5.7123, 1.5071, 52.52893),
}


def rows(d3, d6, d8, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (53.8434, 3.893, 1.5186),  # 1
        (-39.8476, 1.507, 1.86074),
        (-67.6229, d3, None),
        (-21.7663, 1.256, 1.79668),
        (31.6545, 2.763, 1.86074),  # 5
        (-203.4848, d6, None),
        (-84.5769, 1.758, 1.58913),
        (-26.0816, d8, None),
        (0.0, 1.884, None),
        (34.9165, 3.265, 1.5186),  # 10
        (-12.1485, 1.507, 1.80518),
        (-20.8015, d12, None),
        (-79.6581, 2.888, 1.80518),
        (-24.1267, 0.628, None),
        (-65.6891, 1.381, 1.84042),  # 15
        (653.3201, 4.772, None),
        (-14.8026, 1.507, 1.77279),
        (-567.1514, d18, None),  # 18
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
print(json.dumps(out))
