"""Zoom lens, 10 elements, 28.8 to 80.64 mm, f/3.55 to 7.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16, d20
    1: (19.6515, 8.2689, 12.543962),
    2: (9.7382, 4.7129, 26.373073),
    3: (1.28, 2.432, 52.315211),
}


def rows(d4, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-123.6917, 1.408, 1.84042),  # 1
        (20.4097, 3.712, None),
        (24.1357, 3.84, 1.80458),
        (53.427, d4, None),
        (25.4859, 5.248, 1.6228),  # 5
        (-27.0629, 1.024, 1.86074),
        (-46.7967, 2.432, None),
        (15.37, 2.944, 1.67025),
        (82.367, 0.512, None),
        (-90.5145, 1.024, 1.84042),  # 10
        (15.7943, 0.64, None),
        (22.8763, 5.12, 1.60311),
        (-43.0867, 0.64, None),
        (0.0, 2.816, None),
        (-78.1088, 1.152, 1.77279),  # 15
        (70.9341, d16, None),
        (-150.1146, 3.328, 1.61293),
        (-20.398, 2.56, None),
        (-11.9349, 1.28, 1.77279),
        (-29.0633, d20, None),  # 20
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
