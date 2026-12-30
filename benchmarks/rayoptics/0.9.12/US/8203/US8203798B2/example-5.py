"""Endoscope objective with focusing, 8 elements, 1.62 mm, f/6.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 12
EPD = 0.076  # no value depends on it

POSITIONS = {  # d9, d12
    1: (0.18, 0.32),
    2: (0.35, 0.15),
}


def rows(d9, d12):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.42, 1.88814),  # 1
        (1.475, 0.65, None),
        (0.0, 0.3, 1.52498),
        (0.0, 0.05, None),
        (3.85, 0.64, 1.73234),  # 5
        (-3.7, 0.25, None),
        (-3.067, 0.34, 1.77621),
        (4.121, 0.33, 1.85504),
        (5.78, d9, None),
        (1.998, 0.55, 1.77621),  # 10
        (7.369, 0.77, None),
        (0.0, d12, None),
        (5.267, 1.03, 1.77621),
        (95.318, 0.69, None),
        (2.536, 1.41, 1.73234),  # 15
        (-2.309, 0.28, 1.85504),
        (190.963, 0.3, None),
        (0.0, 0.4, 1.51564),
        (0.0, 0.5, None),
        (0.0, 0.75, 1.51825),  # 20
        (0.0, 0.55, 1.61379),  # 21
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
