"""Zoom lens, 9 elements, 41.201 to 77.639 mm, f/11.445 to 21.566. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d16
    1: (2.402, 25.167, 19.683),
    2: (8.706, 27.134, 11.413),
    3: (12.209, 32.435, 2.608),
}


def rows(d5, d11, d16):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (0.0, 6.852, None),  # 1
        (0.0, 0.9, 1.5233),
        (0.0, 0.2, None),
        (23.438, 2.574, 1.497),
        (-34.98, d5, None),  # 5
        (-15.067, 0.7, 2.0006),
        (31.443, 1.338, None),
        (-17.999, 1.0, 1.834),
        (-38.288, 0.2, None),
        (139.047, 3.726, 1.8467),  # 10
        (-16.084, d11, None),
        (147.451, 6.393, 1.497),
        (-31.032, 0.2, None),
        (43.037, 8.056, 1.497),
        (-29.313, 1.5, 1.8467),  # 15
        (-64.148, d16, None),
        (-33.34, 3.116, 1.8467),
        (-19.864, 1.5, 1.7725),
        (127.889, 11.373, None),
        (0.0, 4.2, 1.5168),  # 20
        (0.0, 1.0, None),  # 21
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
