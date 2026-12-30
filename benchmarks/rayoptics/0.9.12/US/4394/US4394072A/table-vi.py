"""Zoom lens, 10 elements, 79.861 to 199.65 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d9, d18
    1: (2.5, 22.573, 33.722, 55.92),
    2: (34.555, 5.531, 18.706, 55.92),
    3: (49.683, 8.112, 1.0, 55.92),
}


def rows(d4, d6, d9, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (65.576, 3.5, 1.805),  # 1
        (44.684, 1.972, None),
        (46.026, 8.0, 1.517),
        (-317.625, d4, None),
        (-146.243, 1.5, 1.517),  # 5
        (103.458, d6, None),
        (-93.56, 1.5, 1.62),
        (27.901, 3.0, 1.785),
        (59.343, d9, None),
        (147.878, 4.0, 1.517),  # 10
        (-128.265, 0.2, None),
        (45.685, 6.2, 1.517),
        (-35.57, 1.5, 1.785),
        (-137.296, 20.646, None),
        (-339.846, 6.0, 1.785),  # 15
        (-56.094, 18.339, None),
        (-28.316, 1.5, 1.785),
        (-68.92, d18, None),  # 18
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
