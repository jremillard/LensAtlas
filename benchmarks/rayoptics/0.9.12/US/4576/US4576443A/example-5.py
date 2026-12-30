"""Zoom lens, 15 elements, 36.1 to 102 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d15, d28
    1: (1.25, 19.63, 10.38, 38.381197),
    2: (18.9, 9.42, 2.95, 45.798229),
    3: (27.47, 2.93, 0.87, 47.887132),
}


def rows(d5, d13, d15, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (113.945, 2.5, 1.80518),  # 1
        (48.739, 8.8, 1.6968),
        (273.913, 0.1, None),
        (56.271, 5.9, 1.757),
        (241.305, d5, None),  # 5
        (661.8, 1.7, 1.83481),
        (24.79, 2.1, None),
        (36.48, 1.5, 1.7725),
        (20.416, 4.97, None),
        (-47.422, 1.3, 1.72916),  # 10
        (68.295, 0.15, None),
        (37.22, 3.4, 1.80518),
        (-139.702, d13, None),
        (67.622, 2.7, 1.6968),
        (-431.361, d15, None),  # 15
        (21.429, 4.6, 1.8061),
        (201.578, 2.13, None),
        (-71.266, 1.35, 1.80518),
        (41.798, 1.86, None),
        (41.455, 1.25, 1.834),  # 20
        (18.156, 6.0, 1.48749),
        (-55.891, 5.76, None),
        (-181.534, 4.2, 1.65128),
        (-23.212, 3.61, None),
        (-16.047, 1.5, 1.834),  # 25
        (-56.22, 0.1, None),
        (186.095, 3.5, 1.65844),
        (-63.844, d28, None),  # 28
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
