"""Wide-angle zoom lens, 8 elements, 100 to 189 mm, f/4 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (65.6161, 4.1469, 109.8871),
    2: (20.5836, 32.9514, 109.8943),
    3: (2.0744, 55.3056, 109.8963),
}


def rows(d6, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (82.65, 4.31, 1.6968),  # 1
        (45.31, 21.19, None),
        (-315.25, 3.75, 1.6968),
        (262.54, 0.71, None),
        (66.92, 7.1, 1.7552),  # 5
        (103.67, d6, None),
        (83.95, 8.49, 1.6968),
        (-326.95, 5.56, None),
        (46.73, 10.61, 1.60729),
        (144.02, 2.57, None),  # 10
        (-493.88, 8.93, 1.84666),
        (43.65, 11.16, None),
        (195.02, 8.1, 1.68893),
        (-95.78, d14, None),
        (121.54, 4.17, 1.48749),  # 15
        (88.2, d16, None),  # 16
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
