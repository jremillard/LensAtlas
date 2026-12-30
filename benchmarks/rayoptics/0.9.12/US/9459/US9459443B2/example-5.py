"""Endoscope objective, 8 elements, 1 to 0.984 mm, f/3.735 to 3.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.049  # no value depends on it

POSITIONS = {  # d9, d11
    1: (1.48113, 0.28799),
    2: (0.63434, 1.13479),
}


def rows(d9, d11):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.6019, 1.883),  # 1
        (1.7554, 0.697, None),
        (0.0, 0.0451, None),
        (0.0, 0.9029, 1.518),
        (0.0, 0.2599, None),  # 5
        (-4.5983, 0.4843, 1.883),
        (5.2759, 0.154, None),
        (3.2577, 2.1439, 1.92286),
        (-45.0144, d9, None),
        (-1.3809, 0.6003, 1.6516),  # 10
        (-1.8282, d11, None),
        (0.0, 0.0451, None),
        (4.9232, 0.9551, 1.48749),
        (-1.7032, 0.3762, 1.883),
        (-2.5955, 0.0301, None),  # 15
        (0.0, 0.0451, None),
        (11.1469, 0.9767, 1.48749),
        (-1.7938, 0.4514, 2.0033),
        (-2.8063, 0.7162, None),
        (0.0, 0.0451, None),  # 20
        (0.0, 0.0497, 1.53),
        (0.0, 5.4293, 1.72916),
        (0.0, 0.015, 1.51),
        (0.0, 0.7524, 1.61062),
        (0.0, 0.301, None),  # 25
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
