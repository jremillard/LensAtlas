"""Zoom lens, 22 elements, 9.5 to 133 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.47  # no value depends on it

POSITIONS = {  # d10, d17, d20, d41
    1: (2.6, 50.76, 4.0, 10.017196),
    2: (34.38, 14.61, 8.37, 10.024726),
    3: (53.98, 2.21, 1.17, 10.002863),
}


def rows(d10, d17, d20, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (-232.61, 2.5, 1.81264),  # 1
        (234.08, 8.73, None),
        (-553.0, 8.31, 1.43496),
        (-126.13, 12.02, None),
        (244.28, 12.39, 1.49845),  # 5
        (-147.31, 0.15, None),
        (86.2, 11.67, 1.49845),
        (2257.02, 0.5, None),
        (56.58, 6.28, 1.69979),
        (78.22, d10, None),  # 10
        (80.39, 1.0, 1.82017),
        (18.69, 4.14, None),
        (-238.72, 0.8, 1.80811),
        (145.49, 3.87, None),
        (-20.4, 0.8, 1.77621),  # 15
        (31.76, 4.59, 1.85501),
        (-47.21, d17, None),
        (-28.33, 0.9, 1.77621),
        (35.47, 4.05, 1.81265),
        (-443.14, d20, None),  # 20
        (0.0, 1.83, None),
        (255.0, 5.26, 1.67),
        (-32.99, 0.1, None),
        (74.08, 6.99, 1.51678),
        (-25.63, 1.4, 1.82017),  # 25
        (-321.97, 0.1, None),
        (50.07, 7.25, 1.58482),
        (-29.92, 1.5, 1.82017),
        (133.07, 14.6, None),
        (296.81, 6.78, 1.51825),  # 30
        (-34.6, 0.15, None),
        (-198.34, 1.5, 1.83932),
        (32.91, 6.67, 1.48915),
        (-107.26, 0.15, None),
        (72.63, 8.42, 1.51825),  # 35
        (-26.85, 1.4, 1.83932),
        (-101.49, 0.15, None),
        (69.95, 6.28, 1.48915),
        (-56.3, 3.4, None),
        (0.0, 55.5, 1.51825),  # 40
        (0.0, d41, None),  # 41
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
