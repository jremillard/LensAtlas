"""Zoom lens, 21 elements, 8.3 to 120.35 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 0.41  # no value depends on it

POSITIONS = {  # d10, d18, d22, d29, d42
    1: (0.8, 52.83, 1.88, 37.5, 9.527399),
    2: (47.95, 5.69, 1.15, 38.23, 9.505828),
}


def rows(d10, d18, d22, d29, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, index."""
    return [
        (-202.714, 2.25, 1.80517),  # 1
        (129.165, 6.01, None),
        (698.773, 6.17, 1.43387),
        (-192.694, 0.12, None),
        (289.875, 7.84, 1.43387),  # 5
        (-155.216, 0.12, None),
        (120.881, 7.84, 1.603),
        (-284.866, 0.12, None),
        (60.184, 6.56, 1.741),
        (187.711, d10, None),  # 10
        (50.686, 0.8, 1.8348),
        (14.117, 5.79, None),
        (-51.808, 0.75, 1.816),
        (32.063, 2.93, None),
        (27.36, 4.77, 1.80517),  # 15
        (-35.677, 0.44, None),
        (-28.055, 0.75, 1.816),
        (108.079, d18, None),
        (-25.579, 0.81, 1.755),
        (57.338, 2.4, 1.84655),  # 20
        (-380.691, 1.87, None),
        (0.0, d22, None),
        (198.768, 4.2, 1.58267),
        (-41.931, 0.12, None),
        (3697.781, 3.7, 1.58913),  # 25
        (-130.171, 0.12, None),
        (60.764, 7.0, 1.48749),
        (-34.789, 1.25, 1.804),
        (-99.04, d29, None),
        (48.761, 4.6, 1.48749),  # 30
        (-71.853, 0.12, None),
        (36.938, 6.45, 1.51454),
        (-35.944, 1.3, 1.834),
        (23.97, 2.27, None),
        (36.636, 8.15, 1.51824),  # 35
        (-23.018, 1.25, 1.804),
        (-201.936, 0.36, None),
        (47.981, 7.35, 1.48749),
        (-30.174, 1.0, None),
        (0.0, 33.0, 1.58267),  # 40
        (0.0, 13.2, 1.51633),
        (0.0, d42, None),  # 42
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
