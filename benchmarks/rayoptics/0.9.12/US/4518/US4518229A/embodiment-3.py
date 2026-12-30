"""Telephoto lens, 9 elements, 346.57 to 390 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d16
    1: (12.0, 19.0, 134.8511),
    2: (24.744, 6.256, 134.8519),
}


def rows(d8, d13, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (199.636, 18.0, 1.4952),  # 1
        (-181.665, 8.373, None),
        (-164.923, 3.0, 1.74),
        (-531.909, 0.884, None),
        (180.628, 12.0, 1.4952),  # 5
        (1824.417, 89.975, None),
        (-82.698, 3.507, 1.62041),
        (-82.717, d8, None),
        (1030.014, 6.712, 1.71736),
        (-69.228, 1.568, 1.61762),  # 10
        (281.867, 4.858, None),
        (-496.327, 1.971, 1.6779),
        (78.661, d13, None),
        (216.109, 2.004, 1.66446),
        (57.186, 5.5, 1.58913),  # 15
        (-184.928, d16, None),  # 16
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
