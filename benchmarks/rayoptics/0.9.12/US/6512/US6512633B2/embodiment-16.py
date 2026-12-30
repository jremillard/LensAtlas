"""Telephoto lens with image stabilizer, 12 elements, 157 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d15, d25
    1: (20.632, 38.9928),
    2: (0.231, 59.395),
}


def rows(d15, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (73.986, 7.405, 1.4931),  # 1
        (815.574, 0.235, None),
        (42.864, 8.093, 1.4931),
        (92.729, 0.267, None),
        (41.557, 6.159, 1.72),  # 5
        (69.854, 1.538, None),
        (87.788, 4.338, 1.721),
        (26.347, 20.823, None),
        (0.0, 1.4, None),
        (215.13, 3.237, 1.7552),  # 10
        (-44.57, 2.428, 1.7106),
        (80.943, 5.568, None),
        (-158.608, 2.428, 1.58144),
        (60.171, 9.088, None),
        (0.0, d15, None),  # 15
        (131.255, 5.129, 1.48749),
        (-48.379, 0.1, None),
        (61.338, 3.278, 1.8205),
        (233.721, 2.011, None),
        (-67.693, 1.9, 1.8205),  # 20
        (-3489.184, 20.821, None),
        (-1757.006, 1.9, 1.71736),
        (87.925, 13.671, None),
        (984.204, 5.591, 1.6968),
        (-51.759, d25, None),  # 25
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
print(json.dumps(out))
