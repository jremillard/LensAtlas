"""Compact zoom lens for 35 mm film, f = 36.2 to 53 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d8, d12
    1: (7.32, 1.908, 13.758, 5.613),
    2: (0.945, 1.908, 12.554, 16.458),
    3: (3.857, 1.908, 12.947, 10.94),
}


def rows(d2, d4, d8, d12):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-35.148, 1.3, 1.57086),  # 1
        (61.193, d2, None),
        (75.049, 3.6, 1.60718),
        (-31.097, d4, None),
        (11.907, 4.0, 1.57086),  # 5
        (-32.563, 1.0, 1.74707),
        (32.563, 2.402, None),
        (0.0, d8, None),
        (-7.833, 1.2, 1.6998),
        (-13.43, 0.2, None),  # 10
        (1405.963, 3.8, 1.7231),
        (-52.074, d12, None),
        (0.0, 6.895, None),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["image_3"] = focus(lens)
print(json.dumps(out))
