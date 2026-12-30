"""Endoscope objective, 4 elements, 1.465 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.073  # no value depends on it

POSITIONS = {  # d2, d7
    1: (5.36, 3.127941),
    2: (5.157, 3.304565),
    3: (4.859, 3.60078),
}


def rows(d2, d7):
    """Surfaces 1 to 7: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.6, 1.51633),  # 1
        (1.685, d2, None),
        (-7.54, 1.0, 1.6968),
        (-3.2, 0.2, None),
        (3.127, 1.6, 1.62041),  # 5
        (-2.483, 0.55, 1.84666),
        (-8.619, d7, None),  # 7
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
