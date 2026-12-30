"""Zoom lens, 14 elements, 26.5 to 30.69 mm, f/2.48 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d13, d18, d24, d32
    1: (3.0, 3.0, 11.5, 14.6, 6.4, 0.574),
    2: (3.201, 7.087, 7.212, 17.352, 3.648, 0.574),
    3: (3.672, 10.92, 2.908, 20.22, 0.78, 0.574),
}


def rows(d8, d11, d13, d18, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (69.9, 2.5, 1.713),  # 1
        (33.336, 7.7, None),
        (138.36, 5.7, 1.744),
        (-89.42, 0.2, None),
        (95.654, 1.9, 1.62041),  # 5
        (26.475, 12.5, None),
        (-26.986, 1.7, 1.713),
        (-57.186, d8, None),
        (-46.699, 1.8, 1.71736),
        (98.548, 9.5, 1.7725),  # 10
        (-36.381, d11, None),
        (51.0, 5.2, 1.805),
        (-560.03, d13, None),
        (89.78, 1.4, 1.62041),
        (20.52, 2.1, None),  # 15
        (24.578, 2.8, 1.7552),
        (39.25, 6.0, None),
        (0.0, d18, None),
        (289.436, 8.2, 1.4931),
        (-26.602, 1.2, None),  # 20
        (-28.898, 1.9, 1.8061),
        (108.692, 4.6, None),
        (-387.627, 7.8, 1.4931),
        (-39.054, d24, None),
        (318.607, 7.5, 1.4931),  # 25
        (-59.95, 0.2, None),
        (67.334, 7.9, 1.4931),
        (-153.244, 25.61, None),
        (0.0, 26.0, 1.5168),
        (0.0, 5.0, None),  # 30
        (0.0, 3.0, 1.50847),
        (0.0, d32, None),  # 32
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
