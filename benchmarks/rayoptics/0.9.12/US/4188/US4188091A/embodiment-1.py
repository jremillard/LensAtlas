"""Telescope objective with mirrors for 100 mm, F/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (51.642, 2.201, 1.72),  # 1
    (86.371, 13.209, None),
    (-32.376, 1.761, 1.56384),
    (-48.693, -1.761, "mirror"),
    (-32.376, -13.209, None),  # 5
    (86.371, -2.201, 1.72),
    (51.642, -0.4, None),
    (-23.181, -0.781, 1.56444),
    (-29.039, 0.781, "mirror"),
    (-23.181, 0.4, None),  # 10
    (51.642, 2.201, 1.72),
    (86.371, 9.006, None),
    (-10.258, 0.3, 1.713),
    (803.637, 3.903, 1.64769),
    (-32.376, 1.761, 1.56384),  # 15
    (-48.693, 10.78639, None),  # 16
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
