"""Zoom lens, 10 elements, 1 to 1.586 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.05  # no value depends on it

POSITIONS = {  # d10, d16, d17, d21
    1: (1.11562, 0.03637, 0.2294, 1.217116),
    2: (0.16443, 0.235, 0.03077, 1.614229),
}


def rows(d10, d16, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (2.10896, 0.06435, 1.8061),  # 1
        (0.9047, 0.22807, None),
        (5.026, 0.16786, 1.61293),
        (-1.73211, 0.0056, None),
        (-1.89286, 0.04196, 1.713),  # 5
        (1.27556, 0.11095, None),
        (1.46504, 0.09792, 1.71736),
        (1.86587, 0.0028, None),
        (1.30302, 0.1119, 1.74077),
        (2.85805, d10, None),  # 10
        (26.66649, 0.08393, 1.713),
        (-4.38342, 0.0028, None),
        (1.59713, 0.08393, 1.713),
        (4.14978, 0.0028, None),
        (0.83574, 0.12589, 1.713),  # 15
        (4.19642, d16, None),
        (0.0, d17, None),
        (-3.2541, 0.09745, 1.8061),
        (0.63899, 0.19795, None),
        (1.98222, 0.10351, 1.713),  # 20
        (-1.20997, d21, None),  # 21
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
