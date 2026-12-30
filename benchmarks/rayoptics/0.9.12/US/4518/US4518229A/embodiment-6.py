"""Telephoto lens, 9 elements, 349.99 to 390 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13, d16
    1: (6.706, 18.013, 153.381),
    2: (19.003, 5.716, 153.3817),
}


def rows(d9, d13, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (169.271, 18.0, 1.4952),  # 1
        (-200.424, 9.121, None),
        (-179.715, 3.0, 1.74),
        (-818.605, 0.934, None),
        (183.561, 12.0, 1.4952),  # 5
        (2531.516, 85.426, None),
        (-90.711, 2.054, 1.58913),
        (-1286.106, 5.0, 1.66998),
        (-101.918, d9, None),
        (-401.027, 5.622, 1.7557),  # 10
        (-112.549, 1.0, None),
        (-124.334, 2.2, 1.713),
        (87.908, d13, None),
        (883.657, 2.004, 1.66446),
        (97.369, 5.5, 1.58913),  # 15
        (-137.676, d16, None),  # 16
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
