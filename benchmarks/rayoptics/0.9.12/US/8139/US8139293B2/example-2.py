"""Zoom projection lens, 11 elements, 16 to 25.6 mm, f/2.64 to 3.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.8  # no value depends on it

POSITIONS = {  # d8, d21, d24
    1: (19.72572, 25.0, 0.07621239),
    2: (2.04975, 34.12, 0.1332151),
}


def rows(d8, d21, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (83.89034, 4.530306, 1.496999),  # 1
        (-39472.72, 0.15, None),
        (32.36923, 1.6, 1.650996),
        (17.38249, 7.301365, None),
        (347.6979, 1.45, 1.882997),  # 5
        (21.92383, 10.79018, None),
        (28.31657, 1.993376, 1.92286),
        (39.11825, d8, None),
        (83.46944, 1.986532, 1.785896),
        (-98.26083, 0.15, None),  # 10
        (27.91382, 2.535763, 1.834807),
        (489.0707, 2.097901, None),
        (-55.78423, 5.591877, 1.84666),
        (0.0, 4.89528, None),
        (-206.7472, 1.45, 1.756998),  # 15
        (-34.31424, 2.04218, 1.784723),
        (23.89549, 0.888141, None),
        (320.1188, 1.45, 1.756998),
        (-45.56951, 0.15, None),
        (49.49416, 2.061378, 1.693495),  # 20
        (-37.53172, d21, None),
        (0.0, 1.05, 1.5068),
        (0.0, 1.11, None),
        (0.0, d24, None),  # 24
    ]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_1_8"] = focal_length(build(table[0:8]))
out["f_9_21"] = focal_length(build(table[8:21]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
