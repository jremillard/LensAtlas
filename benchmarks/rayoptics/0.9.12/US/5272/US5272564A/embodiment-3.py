"""Zoom lens, 13 elements, 135 to 405 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d15, d23
    1: (4.219, 57.577, 40.202, 88.444306),
    2: (65.516, 33.792, 2.69, 88.440591),
    3: (85.949, 10.006, 6.044, 88.435454),
}


def rows(d7, d12, d15, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (148.0, 10.0, 1.49782),  # 1
        (-1118.658, 22.063, None),
        (119.0, 4.0, 1.80411),
        (78.644, 10.0, 1.49782),
        (1063.839, 9.369, None),  # 5
        (-1100.0, 4.0, 1.7495),
        (400.802, d7, None),
        (-1000.0, 3.38, 1.67003),
        (61.167, 8.0, None),
        (-68.0, 3.38, 1.6935),  # 10
        (79.0, 4.72, 1.86074),
        (-548.723, d12, None),
        (187.0, 6.0, 1.5186),
        (-47.0, 3.78, 1.80384),
        (-81.324, d15, None),  # 15
        (64.7, 6.75, 1.49782),
        (-555.0, 11.0, None),
        (-600.0, 4.05, 1.7552),
        (343.422, 55.35, None),
        (165.375, 5.4, 1.60717),  # 20
        (-659.505, 5.8, None),
        (-44.5, 4.05, 1.48749),
        (-95.754, d23, None),  # 23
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
