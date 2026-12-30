"""Telephoto lens with image stabilizer, 11 elements, 235 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17, d23
    1: (2.096, 20.5, 58.0009),
    2: (13.016, 9.579, 58.004),
}


def rows(d11, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (77.674, 15.0, 1.4931),  # 1
        (-463.495, 0.5, None),
        (108.096, 8.0, 1.4931),
        (372.438, 0.5, None),
        (71.928, 8.0, 1.72),  # 5
        (156.279, 5.0, None),
        (-641.461, 4.0, 1.721),
        (51.736, 21.617, None),
        (267.87, 5.0, 1.71736),
        (-502.119, 3.0, None),  # 10
        (0.0, d11, None),
        (293.068, 6.0, 1.7552),
        (-59.485, 2.5, 1.70154),
        (66.17, 8.5, None),
        (-81.921, 3.5, 1.64769),  # 15
        (-735.375, 4.0, None),
        (0.0, d17, None),
        (-173.588, 8.0, 1.48749),
        (-60.294, 25.0, None),
        (-46.053, 4.0, 1.72342),  # 20
        (-65.968, 0.1, None),
        (260.639, 6.0, 1.72),
        (-165.087, d23, None),  # 23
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
