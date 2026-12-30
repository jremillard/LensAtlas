"""Zoom lens, 13 elements, 76.5 to 292 mm, f/4.61 to 5.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d11, d18, d21
    1: (1.7915, 3.5488, 46.3521, 34.913, 38.3281),
    2: (27.3961, 19.7091, 15.6734, 23.8268, 63.9327),
    3: (62.8201, 19.3674, 3.7959, 0.622, 99.3567),
}


def rows(d5, d8, d11, d18, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (284.843, 1.8, 1.80454),  # 1
        (66.244, 7.3, 1.49782),
        (-506.222, 0.2, None),
        (75.029, 7.0, 1.51823),
        (-327.593, d5, None),  # 5
        (-101.06, 1.6, 1.54814),
        (22.847, 4.3, 1.6727),
        (93.254, d8, None),
        (-45.767, 1.5, 1.79631),
        (52.841, 3.5, 1.64831),  # 10
        (-52.363, d11, None),
        (125.53, 1.8, 1.86074),
        (51.372, 4.5, None),
        (119.505, 2.5, 1.64),
        (-105.952, 0.5, None),  # 15
        (49.85, 4.5, 1.6228),
        (-33.059, 1.3, 1.65128),
        (-100.053, d18, None),
        (186.308, 3.0, 1.80458),
        (-44.327, 1.4, 1.80454),  # 20
        (37.341, d21, None),  # 21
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
