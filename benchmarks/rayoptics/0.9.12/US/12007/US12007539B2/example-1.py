"""Projection zoom lens, 16 elements, 96.104 to 153.324 mm, f/2.501 to 2.512. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d33
    1: (2.0, 40.628, 21.142),
    2: (18.014, 20.706, 25.051),
    3: (34.713, 2.748, 26.309),
}


def rows(d6, d16, d33):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (331.504, 2.9, 1.5927),  # 1
        (105.508, 3.67, None),
        (216.617, 4.746, 1.497),
        (4352.007, 0.2, None),
        (93.901, 9.56, 1.497),  # 5
        (-697.051, d6, None),
        (98.815, 8.53, 1.5927),
        (1301.894, 16.459, None),
        (1167.887, 2.0, 1.48749),
        (58.216, 4.911, None),  # 10
        (-124.358, 2.0, 1.48749),
        (54.578, 5.674, None),
        (-83.067, 2.0, 1.48749),
        (433.395, 3.482, None),
        (103.919, 3.857, 1.618),  # 15
        (1451.726, d16, None),
        (0.0, 14.982, None),
        (228.055, 5.733, 1.59282),
        (-136.309, 1.873, None),
        (-81.892, 2.2, 1.673),  # 20
        (-139.756, 30.731, None),
        (55.722, 11.015, 1.497),
        (-214.04, 12.331, None),
        (-240.897, 2.2, 1.7433),
        (66.509, 2.908, None),  # 25
        (130.57, 7.715, 1.59282),
        (-96.97, 14.043, None),
        (-44.44, 2.2, 1.51823),
        (73.917, 2.421, None),
        (89.203, 13.182, 1.497),  # 30
        (-67.925, 2.425, None),
        (93.576, 9.258, 1.59282),
        (-604.424, d33, None),
        (0.0, 95.0, 1.5168),
        (0.0, 3.0, None),  # 35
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
