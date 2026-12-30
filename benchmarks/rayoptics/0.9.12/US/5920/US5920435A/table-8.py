"""Zoom lens, 18 elements, 82.4 to 194 mm, f/4.14 to 5.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d17, d22, d33
    1: (2.01116, 2.05261, 40.31604, 51.033637),
    2: (2.90403, 6.74308, 17.41585, 68.351351),
    3: (2.01106, 11.4557, 1.74949, 80.198875),
}


def rows(d10, d17, d22, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (89.1784, 2.5, 1.86074),  # 1
        (49.0701, 4.1, None),
        (106.7865, 8.1, 1.86074),
        (-106.7865, 0.5, None),
        (1559.0379, 1.8, 1.6172),  # 5
        (53.5159, 9.6, None),
        (-45.7095, 1.8, 1.79504),
        (-171.4311, 0.1, None),
        (100.4498, 3.6, 1.78472),
        (298.8453, d10, None),  # 10
        (123.6358, 5.0, 1.7481),
        (-123.6358, 0.1, None),
        (75.6267, 1.8, 1.78472),
        (31.3233, 7.5, 1.64),
        (284.6918, 0.1, None),  # 15
        (70.5329, 3.3, 1.48749),
        (401.6337, d17, None),
        (307.8626, 1.6, 1.80411),
        (21.1462, 5.4, 1.80458),
        (60.0066, 2.9, None),  # 20
        (-68.4511, 1.6, 1.80411),
        (179.6301, d22, None),
        (0.0, 1.0, None),
        (163.235, 3.7, 1.6968),
        (-91.5164, 0.1, None),  # 25
        (27.283, 7.4, 1.48749),
        (-44.9905, 1.4, 1.80384),
        (32.311, 4.9, 1.48749),
        (260.2126, 15.6, None),
        (145.3796, 5.8, 1.74077),  # 30
        (-45.9845, 14.1, None),
        (-23.6299, 1.4, 1.80411),
        (-120.0792, d33, None),  # 33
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
