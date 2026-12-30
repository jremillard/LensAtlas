"""Zoom lens, 21 elements, 103 to 291 mm, f/4.42 to 5.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 1.0  # no value depends on it

POSITIONS = {  # d19, d24, d39
    1: (2.8628, 54.7331, 64.15158),
    2: (20.3587, 28.0038, 73.385745),
    3: (27.8294, 2.4114, 91.508733),
}


def rows(d19, d24, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (202.3833, 2.5, 1.86074),  # 1
        (74.7234, 2.0616, None),
        (103.7676, 10.101, 1.74),
        (-117.3133, 8.57, None),
        (-416.6663, 1.8, 1.67025),  # 5
        (100.7133, 9.3818, None),
        (-54.6651, 1.8, 1.713),
        (-786.3826, 0.1, None),
        (204.06, 3.3528, 1.86074),
        (892.5335, 2.0, None),  # 10
        (227.4791, 6.6286, 1.80411),
        (-130.5874, 0.1, None),
        (127.5199, 1.8, 1.86074),
        (56.3193, 9.8744, 1.49782),
        (-331.0902, 0.1, None),  # 15
        (144.6848, 4.4213, 1.49782),
        (7715.2325, 0.1, None),
        (113.8541, 4.6776, 1.49782),
        (1014.1073, d19, None),
        (-270.8368, 1.8, 1.80454),  # 20
        (28.826, 6.5396, 1.86074),
        (90.5561, 3.7961, None),
        (-88.4184, 1.8, 1.80411),
        (391.6283, d24, None),
        (0.0, 1.0, None),  # 25
        (119.7663, 4.6332, 1.744),
        (-148.0246, 0.1, None),
        (54.6985, 7.7566, 1.48749),
        (-63.6645, 1.8, 1.86074),
        (437.2122, 0.1, None),  # 30
        (27.3174, 7.7335, 1.52944),
        (401.5286, 2.1415, None),
        (65.8655, 1.8, 1.80411),
        (28.8881, 18.7121, None),
        (129.1625, 4.0621, 1.73038),  # 35
        (-50.1532, 1.6282, None),
        (-26.5763, 1.8, 1.80411),
        (25.0964, 5.7247, 1.59507),
        (-158.4348, d39, None),  # 39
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
