"""Camera lens, 19 elements, 123.5 mm, f/1.6 to 2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.48  # no value depends on it

POSITIONS = {  # d8, d15, d18, d34
    1: (0.77634, 52.58988, 4.01614, 22.934132),
    2: (34.38666, 13.78311, 9.21258, 22.934123),
    3: (50.62356, 2.74391, 4.01488, 22.934157),
}


def rows(d8, d15, d18, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (1502.13023, 2.3, 1.80518),  # 1
        (90.78012, 5.8, None),
        (1926.73228, 4.3, 1.49782),
        (-183.73229, 0.2, None),
        (109.90946, 7.6, 1.60311),  # 5
        (-255.50723, 0.2, None),
        (58.97339, 9.0, 1.60311),
        (888.25417, d8, None),
        (52.54722, 1.0, 1.77279),
        (16.69305, 4.4, None),  # 10
        (-94.40983, 1.3, 1.77279),
        (270.28738, 3.3, None),
        (-18.84218, 1.0, 1.713),
        (29.89061, 3.7, 1.80518),
        (-54.55838, d15, None),  # 15
        (-27.12786, 1.0, 1.77279),
        (48.81202, 3.5, 1.7847),
        (-182.34763, d18, None),
        (-84.05917, 4.4, 1.5168),
        (-28.13976, 0.2, None),  # 20
        (191.32051, 11.0, 1.49782),
        (-23.89707, 1.0, 1.7495),
        (-60.76258, 0.2, None),
        (94.96796, 5.5, 1.48749),
        (-80.33178, 0.2, None),  # 25
        (36.35731, 6.5, 1.48749),
        (647.60464, 25.4564, None),
        (-4355.69598, 1.2, 1.75692),
        (20.13725, 5.01602, None),
        (23.41871, 6.0, 1.50137),  # 30
        (-39.05657, 0.2, None),
        (44.0663, 5.8, 1.50137),
        (-20.99092, 1.0, 1.79631),
        (-92.42991, d34, None),  # 34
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
