"""Zoom lens, 16 elements, 8.5 to 170 mm, f/1.25 to 2.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 15
EPD = 0.42  # no value depends on it

POSITIONS = {  # d5, d11, d14, d31
    1: (0.94, 69.425, 16.546, -0.001685),
    2: (72.842, 10.112, 3.956, -0.000135),
}


def rows(d5, d11, d14, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (158.29, 2.349, 1.81264),  # 1
        (72.924, 9.659, 1.62286),
        (-938.197, 0.113, None),
        (70.662, 6.154, 1.71615),
        (187.327, d5, None),  # 5
        (90.817, 1.315, 1.7762),
        (15.406, 7.137, None),
        (-67.225, 1.128, 1.7762),
        (67.225, 0.047, None),
        (27.985, 3.655, 1.81264),  # 10
        (104.837, d11, None),
        (-34.417, 1.128, 1.8081),
        (62.455, 2.575, 1.81264),
        (-333.098, d14, None),
        (0.0, 2.509, None),  # 15
        (0.0, 7.874, 1.62286),
        (-38.838, 0.263, None),
        (136.253, 4.557, 1.51872),
        (-136.253, 0.113, None),
        (55.611, 11.632, 1.48914),  # 20
        (-32.03, 1.503, 1.80922),
        (125.415, 6.013, None),
        (27.815, 9.518, 1.62286),
        (0.0, 0.132, None),
        (27.019, 7.536, 1.48914),  # 25
        (-169.992, 1.503, 1.80922),
        (15.559, 10.167, None),
        (38.291, 4.764, 1.62286),
        (-38.291, 19.213, None),
        (0.0, 5.0, 1.51824),  # 30
        (0.0, d31, None),  # 31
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
