"""Zoom lens, 10 elements, 35.784 to 78.221 mm, f/3.5 to 7.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d19
    1: (8.6687, 9.31009),
    2: (3.6287, 27.30747),
    3: (0.8387, 49.08519),
}


def rows(d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (16.527, 2.95, 1.5168),  # 1
        (283.195, 1.3, None),
        (-50.0, 1.5, 1.84042),
        (28.531, 1.6, None),
        (-13.141, 2.0, 1.62588),  # 5
        (-21.216, 0.2, None),
        (350.054, 3.0, 1.7495),
        (-37.132, 0.2, None),
        (35.426, 4.0, 1.54814),
        (-9.725, 1.0, 1.86074),  # 10
        (-16.307, 1.71, None),
        (0.0, 1.0, 1.86074),
        (-86.074, d13, None),
        (-22.991, 2.44, 1.78472),
        (-15.257, 3.37, None),  # 15
        (-12.788, 1.08, 1.834),
        (-42.069, 1.9, None),
        (-17.0, 1.18, 1.834),
        (-30.154, d19, None),  # 19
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
