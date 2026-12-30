"""Zoom lens, 16 elements, 51.398 to 97.001 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d20, d24, d30
    1: (23.44, 8.9961, 18.4119, 38.050888),
    2: (9.9471, 11.2133, 14.7629, 52.977746),
    3: (1.5969, 14.5035, 2.3738, 70.430456),
}


def rows(d10, d20, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (85.1201, 2.4, 1.56384),  # 1
        (44.1926, 6.2015, None),
        (132.45366, 6.4078, 1.80384),
        (-177.3884, 6.509, None),
        (370.0285, 2.0, 1.79668),  # 5
        (41.0081, 14.1705, None),
        (-37.4824, 1.8, 1.48749),
        (-387.017, 0.1, None),
        (90.2587, 2.9464, 1.86074),
        (248.8498, d10, None),  # 10
        (306.452, 3.9535, 1.48749),
        (-84.3103, 0.1, None),
        (58.2272, 2.0, 1.80458),
        (39.6512, 6.3123, 1.48749),
        (-154.0806, 0.1, None),  # 15
        (46.8104, 10.457, 1.48749),
        (-51.1195, 1.8, 1.80458),
        (238.8114, 0.1, None),
        (82.5743, 2.4888, 1.58144),
        (163.6888, d20, None),  # 20
        (0.0, 2.0, None),
        (-533.2237, 3.8739, 1.86074),
        (-40.3229, 2.9772, 1.58913),
        (32.1246, d24, None),
        (46.8185, 5.9217, 1.60311),  # 25
        (-55.1505, 2.323, None),
        (75.8824, 2.7158, 1.60717),
        (228.0132, 4.5934, None),
        (-41.4005, 1.8, 1.80458),
        (-812.6967, d30, None),  # 30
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
