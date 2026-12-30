"""Camera lens, 13 elements, 10 to 26 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.51  # no value depends on it

POSITIONS = {  # d7, d12, d23
    1: (9.536, 0.6692, 12.47368),
    2: (5.9749, 4.2229, 13.21232),
    3: (1.7391, 8.4575, 12.79184),
}


def rows(d7, d12, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.5, 1.7918),  # 1
        (42.7807486631, 10.5, 1.6229),
        (-144.5922498554, 0.2, None),
        (49.4193229553, 5.6, 1.6229),
        (367.3769287289, 0.2, None),  # 5
        (20.8181534298, 6.2, 1.694),
        (56.8504832291, d7, None),
        (385.0596842511, 1.0, 1.694),
        (6.8255658394, 5.2, None),
        (-31.4336906296, 3.5, 1.7918),  # 10
        (-7.564067653, 1.0, 1.6229),
        (51.2846812657, d12, None),
        (-39.996800256, 1.2, 1.6229),
        (-15.1636920557, 9.4102, None),
        (-48.7638367387, 3.5, 1.7923),  # 15
        (-5.8578533311, 1.0, 1.7918),
        (-20.9305732884, 2.8052, None),
        (0.0, 1.0, 1.5187),
        (0.0, 3.0, None),
        (154.416306362, 3.0, 1.6229),  # 20
        (-39.603960396, 1.3156, None),
        (22.9922056423, 3.0, 1.6229),
        (0.0, d23, None),  # 23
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
