"""Zoom lens for a projector, 12 elements, 36.82 to 43.79 mm, f/2 to 2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d14, d16, d21, d25
    1: (10.14, 9.48, 1.21, 10.99, 0.64, 1.0758),
    2: (6.22, 9.57, 2.57, 10.0, 4.1, 1.0529),
    3: (3.12, 9.71, 3.88, 8.71, 7.04, 1.03),
}


def rows(d6, d12, d14, d16, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (154.009, 3.7, 1.69948),  # 1
        (-150.157, 0.19, None),
        (88.754, 1.6, 1.4983),
        (24.376, 7.9, None),
        (-39.809, 1.41, 1.62479),  # 5
        (-395.586, d6, None),
        (-78.55, 2.03, 1.88761),
        (-44.689, 0.19, None),
        (45.662, 3.88, 1.83876),
        (-125.463, 0.91, None),  # 10
        (-52.983, 1.22, 1.64373),
        (362.465, d12, None),
        (50.177, 4.01, 1.60524),
        (-52.478, d14, None),
        (-685.927, 0.96, 1.60678),  # 15
        (26.337, d16, None),
        (-17.123, 1.54, 1.70384),
        (156.935, 9.08, 1.4983),
        (-23.029, 0.19, None),
        (-138.128, 4.76, 1.6612),  # 20
        (-38.693, d21, None),
        (71.912, 6.66, 1.72333),
        (-114.881, 15.36, None),
        (0.0, 37.46, 1.51805),
        (0.0, d25, None),  # 25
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
