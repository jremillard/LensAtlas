"""Wide-angle zoom lens, 13 elements, 24 to 35 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d24
    1: (13.33, 36.97644),
    2: (1.5, 47.81633),
}


def rows(d11, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (74.01, 6.0, 1.6031),  # 1
        (244.99, 0.2, None),
        (50.03, 1.5, 1.7725),
        (18.04, 12.0, None),
        (691.03, 1.5, 1.7545),  # 5
        (32.39, 3.5, None),
        (111.3, 4.0, 1.7106),
        (-93.67, 1.0, 1.6405),
        (70.1, 2.5, None),
        (32.38, 3.0, 1.7174),  # 10
        (64.64, d11, None),
        (75.56, 2.5, 1.5173),
        (-96.23, 0.1, None),
        (21.9, 3.36, 1.5173),
        (301.11, 0.1, None),  # 15
        (24.01, 2.0, 1.5173),
        (51.82, 5.29, None),
        (-52.25, 2.0, 1.8052),
        (-24.83, 0.8, 1.7569),
        (18.78, 2.03, None),  # 20
        (-69.23, 2.0, 1.5168),
        (-22.6, 0.1, None),
        (38.07, 2.3, 1.5168),
        (-55.97, d24, None),  # 24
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
