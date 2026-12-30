"""Zoom lens, 8 elements, 0.99234 to 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d16
    1: (0.30565, 0.15683, 1.280952),
    2: (0.36881, 0.09368, 1.408303),
}


def rows(d4, d8, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (3.8596, 0.14035, 1.60311),  # 1
        (0.0, 0.03494, None),
        (7.5094, 0.06316, 1.60729),
        (0.6628, d4, None),
        (4.0216, 0.05263, 1.60729),  # 5
        (0.7421, 0.16742, None),
        (1.2428, 0.10526, 1.72342),
        (-30.643, d8, None),
        (1.0579, 0.3614, 1.60311),
        (-1.5508, 0.33634, None),  # 10
        (-0.6291, 0.03509, 1.74077),
        (1.9835, 0.01856, None),
        (-2.8834, 0.09474, 1.6935),
        (-0.6405, 0.00702, None),
        (25.905, 0.09123, 1.6935),  # 15
        (-1.0729, d16, None),  # 16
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
print(json.dumps(out))
