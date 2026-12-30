"""Zoom lens, 14 elements, 72.48 to 202.43 mm, f/2.86 to 4.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d24
    1: (4.14, 38.99, 38.43674),
    2: (10.64, 16.259, 54.2152),
    3: (14.26, 0.85, 65.74348),
}


def rows(d7, d12, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (85.153, 4.5, 1.517),  # 1
        (577.955, 0.1, None),
        (77.955, 9.5, 1.589),
        (-186.3, 2.7, 1.805),
        (293.223, 0.1, None),  # 5
        (91.444, 5.5, 1.517),
        (-1705.019, d7, None),
        (-2183.251, 2.0, 1.773),
        (35.305, 6.795, None),
        (-47.951, 2.0, 1.697),  # 10
        (36.239, 6.0, 1.805),
        (348.673, d12, None),
        (75.843, 4.0, 1.77),
        (-399.249, 0.1, None),
        (51.469, 4.0, 1.653),  # 15
        (322.35, 0.1, None),
        (77.23, 7.4, 1.487),
        (-81.272, 1.8, 1.785),
        (81.349, 29.293, None),
        (46.199, 4.8, 1.497),  # 20
        (-83.668, 9.333, None),
        (-31.364, 1.8, 1.773),
        (551.639, 3.5, 1.785),
        (-113.624, d24, None),  # 24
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
