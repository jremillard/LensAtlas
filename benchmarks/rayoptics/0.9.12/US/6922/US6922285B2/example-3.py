"""Zoom lens, 21 elements, 4.19 to 8.38 mm, f/2.1 to 4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.21  # no value depends on it

POSITIONS = {  # d12, d18, d27, d29, d35
    1: (29.39, 4.65, 1.84, 3.18, 2.247534),
    2: (3.04, 14.1, 18.74, 3.18, 2.241799),
}


def rows(d12, d18, d27, d29, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (50.27, 2.37, 1.72515),  # 1
        (330.486, 0.2, None),
        (21.431, 0.7, 1.883),
        (10.91, 6.22, None),
        (-1085.209, 1.2, 1.7859),  # 5
        (13.449, 33.0, None),
        (0.0, 18.0, 1.60311),
        (0.0, 0.75, None),
        (0.0, 6.2, None),
        (-50.226, 1.78, 1.834),  # 10
        (-19.098, 0.9, 1.48749),
        (94.439, d12, None),
        (-15.879, 1.53, 1.51742),
        (-18.029, 0.2, None),
        (628.911, 2.46, 1.51633),  # 15
        (-60.908, 0.2, None),
        (86.213, 2.43, 1.60311),
        (-218.347, d18, None),
        (27.393, 4.97, 1.497),
        (91.863, 1.8, 1.58476),  # 20
        (47.174, 0.3, None),
        (21.329, 4.5, 1.497),
        (-151.684, 2.21, None),
        (60.501, 1.0, 1.834),
        (12.182, 6.01, 1.48749),  # 25
        (-16.707, 0.9, 1.834),
        (-101.409, d27, None),
        (-286.374, 1.55, 1.48749),
        (-45.71, d29, None),
        (0.0, 0.81, 1.55),  # 30
        (0.0, 1.6, 1.52),
        (0.0, 0.57, 1.55),
        (0.0, 20.0, 1.58913),
        (0.0, 0.8, 1.51633),
        (0.0, d35, None),  # 35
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
