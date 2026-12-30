"""Camera lens, 9 elements, 1 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.988, 0.05362, 1.623),  # 1
    (0.7849, 0.30053, None),
    (-10.757, 0.27752, 1.7031),
    (-3.0655, 0.00262, None),
    (0.9888, 0.0568, 1.7844),  # 5
    (0.584, 0.26857, None),
    (1.0145, 0.49112, 1.744),
    (-1.6585, 0.17648, 1.6401),
    (-1.1749, 0.07075, None),
    (1.544, 0.0729, 1.7013),  # 10
    (1.2392, 0.11513, None),
    (-0.7751, 0.04137, 1.8466),
    (2.2732, 0.06383, None),
    (-1.881, 0.12565, 1.729),
    (-0.6893, 0.00218, None),  # 15
    (4.9915, 0.15193, 1.7347),
    (-1.317666, 1.2587, None),  # 17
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
