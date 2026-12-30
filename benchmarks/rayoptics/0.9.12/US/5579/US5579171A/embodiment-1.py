"""Zoom lens, 14 elements, 100 to 299.4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13, d16, d26
    1: (2.79132, 41.4728, 21.8264, 56.511428),
    2: (55.3838, 2.2453, 8.4614, 56.511444),
}


def rows(d7, d13, d16, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (108.2, 8.8, 1.49782),  # 1
        (-4776.2252, 15.8929, None),
        (84.9, 3.2, 1.79631),
        (55.8, 12.4, 1.49782),
        (832.6739, 2.5971, None),  # 5
        (3300.0, 3.3, 1.749501),
        (280.6838, d7, None),
        (-515.0, 3.5, 1.74),
        (-73.85, 2.0, 1.772789),
        (59.0, 6.0, None),  # 10
        (-63.0, 2.0, 1.713),
        (58.6, 3.5, 1.804581),
        (-3068.9296, d13, None),
        (131.5, 6.0, 1.531721),
        (-36.4, 2.0, 1.804581),  # 15
        (-64.5181, d16, None),
        (0.0, 1.0, None),
        (45.42, 5.5, 1.49782),
        (-103.422, 6.2, None),
        (-83.95, 3.0, 1.68893),  # 20
        (-3732.2486, 5.0, None),
        (0.0, 37.0, None),
        (195.0, 3.5, 1.71736),
        (-141.2622, 3.0, None),
        (-35.15, 3.0, 1.651599),  # 25
        (-110.5743, d26, None),  # 26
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
print(json.dumps(out))
