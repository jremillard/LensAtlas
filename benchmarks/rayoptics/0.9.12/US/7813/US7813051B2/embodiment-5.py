"""Zoom lens, 20 elements, 25.75 to 340.02 mm, f/3.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d22, d29, d35
    1: (1.5, 33.01, 9.81, 3.2, 39.509278),
    2: (52.5, 14.71, 5.7, 5.85, 67.959324),
    3: (86.12, 3.0, 1.86, 5.68, 75.585315),
}


def rows(d6, d14, d22, d29, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (150.874, 2.8, 1.834),  # 1
        (73.855, 0.1, None),
        (72.416, 9.93, 1.497),
        (-513.158, 0.15, None),
        (71.026, 8.5, 1.497),  # 5
        (287.739, d6, None),
        (42.494, 1.3, 1.804),
        (21.43, 3.77, None),
        (224.25, 1.2, 1.7957),
        (16.433, 6.08, 1.71341),  # 10
        (82.413, 2.11, None),
        (-29.013, 1.2, 1.7725),
        (27.892, 3.42, 1.80518),
        (-732.459, d14, None),
        (28.996, 3.64, 1.60311),  # 15
        (-67.535, 0.1, None),
        (46.626, 3.52, 1.497),
        (-38.052, 1.2, 1.80026),
        (-567.623, 2.0, None),
        (-36.211, 1.2, 1.74179),  # 20
        (20.506, 4.06, 1.76433),
        (127.148, d22, None),
        (-7022.53, 4.81, 1.52636),
        (-29.205, 0.1, None),
        (62.972, 2.7, 1.618),  # 25
        (-155.628, 0.1, None),
        (27.452, 5.2, 1.48749),
        (-27.13, 1.2, 1.80276),
        (129.952, d29, None),
        (-88.356, 1.2, 1.804),  # 30
        (39.528, 3.6, None),
        (572.88, 1.2, 1.8061),
        (29.849, 0.1, None),
        (28.392, 6.17, 1.67422),
        (-49.823, d35, None),  # 35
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
