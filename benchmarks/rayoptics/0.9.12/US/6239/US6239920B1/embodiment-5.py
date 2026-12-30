"""Zoom lens, 9 elements, 4.8 to 13 mm, f/5.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.24  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d19
    1: (1.501, 9.342, 4.497, 1.009, 6.726841),
    2: (5.955, 4.884, 2.229, 3.277, 6.679243),
    3: (8.169, 2.674, 0.8, 4.706, 6.631989),
}


def rows(d6, d11, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (38.284, 0.9913, 1.81263),  # 1
        (18.467, 1.849, None),
        (41.628, 3.298, 1.62555),
        (-64.171, 0.2, None),
        (14.884, 2.889, 1.77621),  # 5
        (49.574, d6, None),
        (56.945, 0.718, 1.8393),
        (4.646, 2.361, None),
        (-11.77, 0.733, 1.69975),
        (8.889, 2.497, 1.85505),  # 10
        (-105.857, d11, None),
        (0.0, 1.68, None),
        (22.418, 2.125, 1.74794),
        (-21.124, d14, None),
        (12.302, 1.116, 1.85505),  # 15
        (5.039, 3.651, 1.62555),
        (-18.44, d17, None),
        (0.0, 4.21, 1.51872),
        (0.0, d19, None),  # 19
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
