"""Wide-angle zoom lens, 11 elements, 100 to 189 mm, f/4 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d21
    1: (68.2795, 4.1667, 103.5703),
    2: (21.3655, 31.0781, 103.5822),
    3: (2.0831, 51.9614, 103.5935),
}


def rows(d6, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (85.496, 4.17, 1.6968),  # 1
        (44.543, 19.14, None),
        (-244.153, 3.33, 1.6968),
        (395.064, 0.16, None),
        (66.007, 5.82, 1.7552),  # 5
        (105.219, d6, None),
        (75.991, 8.31, 1.62299),
        (-341.577, 5.56, None),
        (54.235, 5.08, 1.67003),
        (98.156, 0.42, None),  # 10
        (58.163, 4.28, 1.51742),
        (114.48, 3.52, None),
        (-772.289, 7.02, 1.84666),
        (42.489, 13.62, None),
        (221.276, 6.12, 1.68893),  # 15
        (-94.558, d16, None),
        (833.334, 2.78, 1.58913),
        (91.667, 2.22, None),
        (112.083, 8.33, 1.56883),
        (-277.778, 2.78, 1.58267),  # 20
        (464.309, d21, None),  # 21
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
