"""Endoscope objective, 11 elements, 0.97 to 1.11 mm, f/3.999 to 4.509. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.048  # no value depends on it

POSITIONS = {  # d10, d14
    1: (1.92279, 0.2105),
    2: (0.607, 1.52629),
}


def rows(d10, d14):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.307, 1.883),  # 1
        (1.3507, 0.7487, None),
        (-5.3426, 0.307, 1.883),
        (2.1305, 1.1027, 1.48749),
        (-2.5097, 0.3947, None),  # 5
        (-7.6146, 0.3688, 1.883),
        (1.7945, 1.1137, 1.80518),
        (-4.539, 0.6058, None),
        (-3.721, 0.5702, 1.48749),
        (-2.1761, d10, None),  # 10
        (0.0, 0.0, None),
        (2.4496, 0.4386, 1.48749),
        (-3.239, 0.2807, 1.74077),
        (0.0, d14, None),
        (4.5474, 0.2807, 1.816),  # 15
        (1.5642, 0.1986, None),
        (2.139, 1.2632, 1.51742),
        (-1.4887, 0.2807, 1.95906),
        (-1.9433, 0.7334, None),
        (0.0, 5.2193, 1.63854),  # 20
        (0.0, 0.0, None),  # 21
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
print(json.dumps(out))
