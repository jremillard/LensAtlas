"""Zoom projection lens, 10 elements, 100 to 62.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d15, d21, d23
    1: (1055.795, 0.0, 9.42, 33.54, 0.041512),
    2: (1052.082, 10.82, 7.48, 24.66, 0.063938),
    3: (1056.094, 21.35, 9.16, 12.45, 0.042571),
}


def rows(d5, d15, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (20.89, 1.98, 1.6195),  # 1
        (44.62, 1.38, None),
        (-220.52, 1.81, 1.72),
        (28.27, 0.49, None),
        (0.0, d5, None),  # 5
        (25.64, 5.73, 1.4931),
        (-76.79, 0.81, None),
        (29.67, 3.71, 1.4875),
        (7022.96, 0.54, None),
        (26.65, 3.5, 1.4875),  # 10
        (88.13, 2.7, None),
        (-39.49, 6.72, 1.8075),
        (19.38, 3.62, None),
        (102.01, 3.56, 1.62),
        (-36.49, d15, None),  # 15
        (-24.39, 2.09, 1.7725),
        (80.67, 1.36, None),
        (63.51, 3.66, 1.6129),
        (-405.29, 2.73, None),
        (77.85, 3.87, 1.6129),  # 20
        (-142.67, d21, None),
        (0.0, 3.14, 1.5168),
        (0.0, d23, None),  # 23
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = abs(magnification(lens))
print(json.dumps(out))
