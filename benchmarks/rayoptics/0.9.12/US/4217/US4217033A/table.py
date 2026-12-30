"""Zoom lens, 15 elements, 0.666 to 2.863 mm, f/1.2 to 1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.033  # no value depends on it

POSITIONS = {  # d6, d11, d13, d30
    1: (0.063, 1.529, 0.501, 0.8709659),
    2: (0.635, 0.929, 0.529, 0.8708475),
    3: (1.635, 0.278, 0.18, 0.8688493),
}


def rows(d6, d11, d13, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (6.626, 0.139, 1.805),  # 1
        (2.734, 0.077, None),
        (2.734, 0.499, 1.62),
        (-21.705, 0.008, None),
        (2.806, 0.233, 1.667),  # 5
        (18.186, d6, None),
        (6.973, 0.077, 1.713),
        (1.143, 0.317, None),
        (-1.817, 0.077, 1.62),
        (1.817, 0.213, 1.805),  # 10
        (0.0, d11, None),
        (-1.237, 0.077, 1.744),
        (-4.629, d13, None),
        (6.802, 0.213, 1.62),
        (-2.883, 0.008, None),  # 15
        (4.703, 0.17, 1.62),
        (-7.12, 0.077, None),
        (0.0, 0.387, 1.517),
        (0.0, 0.116, None),
        (0.0, 0.139, None),  # 20
        (2.294, 0.224, 1.62),
        (-7.306, 0.008, None),
        (1.225, 0.221, 1.62),
        (2.66, 0.31, None),
        (-1.29, 0.166, 1.847),  # 25
        (1.29, 0.252, None),
        (-70.722, 0.255, 1.713),
        (-0.947, 0.008, None),
        (1.137, 0.174, 1.62),
        (4.42, d30, None),  # 30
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
