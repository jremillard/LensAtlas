"""Zoom lens, 8 elements, 1 to 2 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d12, d16
    1: (2.12, 0.19, 0.91, 0.6379828),
    2: (1.45, 0.2, 1.57, 0.6205041),
    3: (0.99, 0.23, 2.01, 0.5951368),
}


def rows(d4, d8, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (3.93, 0.1, 1.673),  # 1
        (-4.69, 0.004, None),
        (-7.19, 0.07, 1.62),
        (0.89, d4, None),
        (0.92, 0.16, 1.639),  # 5
        (-19.68, 0.08, None),
        (1.22, 0.13, 1.63),
        (-19.14, d8, None),
        (-1.62, 0.04, 1.673),
        (0.39, 0.01, None),  # 10
        (0.43, 0.08, 1.658),
        (1.18, d12, None),
        (23.63, 0.04, 1.689),
        (-6.81, 0.004, None),
        (0.92, 0.09, 1.713),  # 15
        (3.03, d16, None),  # 16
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
