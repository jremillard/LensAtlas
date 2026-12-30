"""Zoom projection lens, 13 elements, 1 to 1.23 mm, f/1.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d17, d26
    1: (0.58994, 0.31288, 0.20874, 0.27504, 0.2520765),
    2: (0.49784, 0.23374, 0.3399, 0.31512, 0.2520706),
    3: (0.41627, 0.15451, 0.52617, 0.28965, 0.2520691),
}


def rows(d6, d12, d15, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (4.7305, 0.14906, 1.73688),  # 1
        (-15.202, 0.00589, None),
        (3.0507, 0.06676, 1.51402),
        (0.896, 0.34724, None),
        (-1.8474, 0.05302, 1.58352),  # 5
        (1.8771, d6, None),
        (-16.5348, 0.12174, 1.76912),
        (-2.2377, 0.02057, None),
        (1.6307, 0.17279, 1.83496),
        (-10.8289, 0.3811, None),  # 10
        (-2.1032, 0.04909, 1.49),
        (1.8833, d12, None),
        (4.178, 0.03927, 1.835),
        (1.0455, 0.19288, 1.82042),
        (-2.1825, d15, None),  # 15
        (1.1186, 0.03338, 1.48998),
        (0.8428, d17, None),
        (-0.7785, 0.04123, 1.83492),
        (3.5123, 0.23039, 1.49989),
        (-0.958, 0.00596, None),  # 20
        (6.6266, 0.16494, 1.83502),
        (-1.9, 0.0059, None),
        (3.6286, 0.12567, 1.83501),
        (-5.1707, 0.2, None),
        (0.0, 0.93858, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
out["f_group1"] = None  # this program cannot calculate it
out["f_group2"] = None  # this program cannot calculate it
out["f_group5"] = None  # this program cannot calculate it
print(json.dumps(out))
