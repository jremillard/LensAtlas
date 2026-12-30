"""Zoom lens, 18 elements, 16 to 192 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d8, d15, d18, d33
    1: (2.94, 65.27, 2.14, 36.11502),
    2: (45.66, 11.75, 12.95, 36.10843),
    3: (66.45, 1.76, 2.14, 36.10777),
}


def rows(d8, d15, d18, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (222.863, 12.0, 1.56873),  # 1
        (-324.366, 0.2, None),
        (163.746, 10.5, 1.56873),
        (-1106.264, 3.5, None),
        (-247.772, 3.5, 1.76182),  # 5
        (341.708, 0.2, None),
        (94.481, 13.0, 1.48749),
        (-816.61, d8, None),
        (-142.872, 1.0, 1.65844),
        (38.188, 6.0, None),  # 10
        (238.915, 1.0, 1.65844),
        (28.492, 6.5, None),
        (-77.07, 1.0, 1.51633),
        (24.079, 4.0, 1.78472),
        (106.026, d15, None),  # 15
        (-38.151, 1.1, 1.51823),
        (29.987, 2.8, 1.54072),
        (2871.455, d18, None),
        (304.397, 3.2, 1.48749),
        (-48.494, 0.2, None),  # 20
        (87.1, 2.8, 1.48749),
        (-189.365, 0.304, None),
        (90.349, 5.0, 1.47069),
        (-1331.652, 0.4, None),
        (34.467, 9.0, 1.47069),  # 25
        (-48.453, 2.0, 1.8061),
        (117.339, 18.0, None),
        (88.057, 2.0, 1.80518),
        (32.739, 3.0, None),
        (148.485, 6.5, 1.47069),  # 30
        (-45.295, 0.3, None),
        (31.821, 6.5, 1.47069),
        (-273.756, d33, None),  # 33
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
