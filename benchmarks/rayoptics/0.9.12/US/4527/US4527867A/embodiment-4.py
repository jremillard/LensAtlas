"""Zoom lens, 16 elements, 28.8 to 97 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14, d19, d24, d27
    1: (38.047, 3.276, 13.647, 0.831, 41.868946),
    2: (13.969, 12.623, 8.514, 5.963, 41.869813),
    3: (0.913, 27.011, 1.779, 12.699, 41.871555),
}


def rows(d7, d14, d19, d24, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (167.347, 4.5, 1.65844),  # 1
        (-519.92, 0.1, None),
        (131.827, 2.0, 1.713),
        (38.0, 7.33, None),
        (-153.44, 1.5, 1.755),  # 5
        (37.832, 3.9, 1.84666),
        (75.998, d7, None),
        (87.981, 4.88, 1.6968),
        (-34.19, 1.1, 1.84666),
        (-112.137, 0.1, None),  # 10
        (165.71, 3.04, 1.5168),
        (-67.114, 0.1, None),
        (27.957, 4.0, 1.5168),
        (76.952, d14, None),
        (67.435, 1.0, 1.5168),  # 15
        (36.999, 1.9, None),
        (-32.339, 1.0, 1.6968),
        (17.706, 2.2, 1.80518),
        (46.091, d19, None),
        (-639.11, 3.92, 1.744),  # 20
        (-28.382, 0.1, None),
        (68.486, 7.5, 1.58913),
        (-21.141, 1.1, 1.80518),
        (-5298.5, d24, None),
        (237.362, 1.2, 1.713),  # 25
        (54.862, 3.4, 1.68893),
        (-352.816, d27, None),  # 27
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
