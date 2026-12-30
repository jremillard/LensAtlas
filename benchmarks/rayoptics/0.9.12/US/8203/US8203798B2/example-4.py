"""Endoscope objective with focusing, 9 elements, 1.46 mm, f/7.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 14
EPD = 0.068  # no value depends on it

POSITIONS = {  # d11, d14
    1: (0.2, 1.52),
    2: (0.24, 1.48),
}


def rows(d11, d14):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.45, 1.88814),  # 1
        (2.0, 0.86, None),
        (2.799, 0.27, 1.77621),
        (0.995, 0.28, None),
        (0.0, 0.3, 1.52498),  # 5
        (0.0, 0.02, None),
        (5.869, 0.34, 1.73234),
        (-5.869, 0.21, 1.85504),
        (-7.222, 0.14, None),
        (3.341, 1.22, 1.85504),  # 10
        (1.425, d11, None),
        (3.024, 0.7, 1.77621),
        (-1.505, 0.2, None),
        (0.0, d14, None),
        (32.03, 0.2, 1.77621),  # 15
        (2.664, 0.29, None),
        (2.161, 0.96, 1.73234),
        (-2.794, 0.28, 1.85504),
        (9.518, 0.2, None),
        (0.0, 0.4, 1.51564),  # 20
        (0.0, 0.28, None),
        (0.0, 0.8, 1.51825),
        (0.0, 0.55, 1.61379),  # 23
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
