"""Camera lens, 9 elements, 51.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d15, d19
    1: (1e10, 42.6244, 2.3912, 45.810639),
    2: (112.0831, 23.2434, 21.7722, 45.809823),
    3: (69.1333, 3.8624, 41.1532, 45.807887),
}


def rows(d2, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 8.0, 1.5168),  # 1
        (0.0, d2, None),
        (43.499, 3.0, 1.76684),
        (18.717, 9.0, None),
        (33.011, 3.0, 1.75692),  # 5
        (98.598, 0.1, None),
        (30.127, 4.5, 1.79668),
        (-300.0, 2.0, 1.64831),
        (27.511, 9.49, None),
        (-47.134, 3.0, 1.80518),  # 10
        (39.212, 1.2, None),
        (54.978, 7.0, 1.79668),
        (-28.357, 0.1, None),
        (74.48, 3.5, 1.77279),
        (416.366, d15, None),  # 15
        (120.0, 5.5, 1.60342),
        (-39.037, 2.0, None),
        (-36.689, 2.0, 1.79668),
        (171.93, d19, None),  # 19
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
out["m_2"] = magnification(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
