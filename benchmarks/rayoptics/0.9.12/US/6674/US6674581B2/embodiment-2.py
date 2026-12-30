"""Zoom lens, 16 elements, 11.5 to 230 mm, f/1.65 to 3.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 15
EPD = 0.58  # no value depends on it

POSITIONS = {  # d5, d11, d14, d31
    1: (0.984, 72.729, 17.333, -0.001233),
    2: (76.308, 10.593, 4.145, 0.002021),
}


def rows(d5, d11, d14, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (165.822, 2.461, 1.81264),  # 1
        (76.395, 10.119, 1.62286),
        (-982.844, 0.118, None),
        (74.025, 6.447, 1.71615),
        (196.241, d5, None),  # 5
        (95.139, 1.378, 1.7762),
        (16.139, 7.476, None),
        (-70.424, 1.181, 1.7762),
        (70.424, 0.049, None),
        (29.317, 3.829, 1.81264),  # 10
        (109.826, d11, None),
        (-36.055, 1.181, 1.8081),
        (65.427, 2.697, 1.81264),
        (-348.95, d14, None),
        (0.0, 2.628, None),  # 15
        (691.47, 6.506, 1.62286),
        (-47.321, 0.118, None),
        (171.62, 4.262, 1.62286),
        (-171.62, 0.118, None),
        (54.09, 10.66, 1.48914),  # 20
        (-41.45, 1.575, 1.81077),
        (88.043, 0.118, None),
        (29.741, 8.997, 1.62286),
        (1148.88, 0.138, None),
        (27.519, 8.347, 1.48914),  # 25
        (-132.735, 1.378, 1.81077),
        (18.577, 10.241, None),
        (58.787, 4.38, 1.62286),
        (-58.787, 32.131, None),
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
