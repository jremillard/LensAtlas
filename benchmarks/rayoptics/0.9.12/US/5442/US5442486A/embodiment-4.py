"""Zoom lens, 19 elements, 1200.006 to 1700 mm, f/5.8 to 8.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14, d17, d24, d32, d35
    1: (212.2808, 31.5512, 233.9327, 48.6876, 100.6661, 43.2984),
    2: (212.2808, 31.5512, 245.4642, 24.1954, 113.6268, 43.2983),
    3: (212.2808, 31.5512, 253.9102, 3.3353, 126.0409, 43.2983),
}


def rows(d8, d14, d17, d24, d32, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (815.742, 13.3, 1.5168),  # 1
        (-1530.671, 4.8, None),
        (454.79, 21.8, 1.49782),
        (-797.345, 13.57, None),
        (-688.538, 7.0, 1.7495),  # 5
        (928.58, 0.3, None),
        (352.84, 17.3, 1.49782),
        (-19782.0, d8, None),
        (-1091.334, 6.6, 1.80458),
        (-326.047, 5.6, 1.6968),  # 10
        (202.657, 11.15, None),
        (-396.087, 9.2, 1.80458),
        (-140.999, 4.1, 1.79631),
        (-2386.808, d14, None),
        (26135.118, 6.4, 1.7495),  # 15
        (489.367, 10.3, 1.49782),
        (-194.419, d17, None),
        (201.277, 7.3, 1.74),
        (-118.083, 2.9, 1.74443),
        (119.989, 6.3, None),  # 20
        (-163.06, 3.7, 1.78797),
        (581.004, 0.1, None),
        (66.427, 4.0, 1.6516),
        (65.914, d24, None),
        (94.244, 7.6, 1.6228),  # 25
        (-249.595, 3.4, 1.80454),
        (102.973, 3.3, None),
        (964.783, 6.9, 1.48749),
        (-156.566, 0.1, None),
        (126.183, 4.8, 1.48749),  # 30
        (-389.436, 50.0, None),
        (0.0, d32, None),
        (0.0, 2.0, 1.5168),
        (0.0, 90.0, None),
        (0.0, d35, None),  # 35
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
