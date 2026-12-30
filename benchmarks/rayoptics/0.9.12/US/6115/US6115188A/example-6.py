"""Telephoto lens, 16 elements, 294.59 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (109.004, 20.0, 1.43875),  # 1
    (-337.044, 7.68, None),
    (120.763, 10.68, 1.496999),
    (1437.484, 3.4, None),
    (-357.888, 4.5, 1.834807),  # 5
    (162.77, 2.19, None),
    (66.497, 12.0, 1.496999),
    (213.508, 8.57, None),
    (78.563, 4.3, 1.783),
    (46.466, 11.47, None),  # 10
    (70.759, 6.0, 1.805177),
    (111.421, 12.46, None),
    (223.657, 6.4, 1.846659),
    (-95.192, 2.2, 1.873996),
    (74.016, 34.25, None),  # 15
    (0.0, 0.15, None),
    (95.372, 1.8, 1.846658),
    (39.225, 8.0, 1.788001),
    (-317.147, 1.0, None),
    (85.813, 4.81, 1.846658),  # 20
    (-148.467, 1.7, 1.693501),
    (39.654, 4.31, None),
    (-109.978, 1.65, 1.772499),
    (70.657, 2.5, None),
    (92.243, 5.09, 1.743198),  # 25
    (-82.526, 1.65, 1.846658),
    (-545.554, 0.15, None),
    (70.252, 4.0, 1.772499),
    (221.586, 10.0, None),
    (0.0, 2.0, 1.51633),  # 30
    (0.0, 74.680464, None),  # 31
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
