"""Endoscope objective, 4 elements, 1.506 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.075  # no value depends on it

POSITIONS = {  # d6, d11
    1: (1.424, 3.331),
    2: (1.2, 3.555),
    3: (0.912, 3.843),
    4: (0.62, 4.135),
}


def rows(d6, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3, 1.51633),  # 1
        (1.392, 0.4, None),
        (0.0, 2.4, 1.8061),
        (0.0, 0.1, None),
        (0.0, 2.2, 1.8061),  # 5
        (0.0, d6, None),
        (0.0, 1.0, 1.6968),
        (-4.09, 0.2, None),
        (3.902, 1.5, 1.62041),
        (-2.19, 0.5, 1.78472),  # 10
        (-6.541, d11, None),  # 11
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
