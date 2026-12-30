"""Endoscope objective, 9 elements, 1 mm, f/3.57, two focus positions. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d9, d18
    1: (0.48, 1.75, 4.77),
    2: (1.25, 0.99, 4.69),
}


def rows(d7, d9, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.52, 1.883),  # 1
        (1.77, 1.85, None),
        (0.0, 0.59, 1.521),
        (0.0, 1.12, None),
        (-8.674, 0.52, 1.883),  # 5
        (2.018, 1.71, 1.84666),
        (0.0, d7, None),
        (2.127, 0.88, 1.48749),
        (2.212, d9, None),
        (0.0, 0.07, None),  # 10
        (4.378, 1.15, 1.63854),
        (-1.665, 0.44, 1.883),
        (-9.226, 0.04, None),
        (197.416, 0.81, 1.69895),
        (-3.827, 0.04, None),  # 15
        (8.514, 0.99, 1.48749),
        (-4.078, 0.44, 1.95906),
        (-10.722, d18, None),  # 18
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
