"""Zoom lens, 25 elements, 6 to 48 mm, f/2 to 2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 26
EPD = 0.3  # no value depends on it

POSITIONS = {  # d10, d17, d25, d26, d37, d47
    1: (18.4336, 0.819, 36.8267, 8.1729, 8.3638, 12.987272),
    2: (14.7163, 26.1191, 15.2438, 6.0173, 9.4596, 14.04705),
    3: (12.013, 41.5662, 2.5, 2.0, 17.9544, 9.569368),
}


def rows(d10, d17, d25, d26, d37, d47):
    """Surfaces 1 to 47: radius (0 is flat), thickness, index."""
    return [
        (101.3208, 1.5, 1.69979),  # 1
        (41.8728, 24.0, None),
        (-76.325, 1.5, 1.48915),
        (596.8501, 0.1, None),
        (79.1635, 5.0, 1.81265),  # 5
        (151.5921, 0.8, None),
        (164.0012, 1.5, 1.81265),
        (109.0124, 0.15, None),
        (108.8846, 11.0, 1.62033),
        (-135.777, d10, None),  # 10
        (322.6634, 1.2, 1.62058),
        (39.5509, 11.5, 1.49845),
        (-204.2896, 0.1, None),
        (62.1166, 5.5, 1.4572),
        (-627.014, 0.15, None),  # 15
        (50.7693, 4.5, 1.48915),
        (146.3386, d17, None),
        (87.9967, 1.0, 1.69974),
        (12.2159, 5.1, None),
        (-336.6204, 1.0, 1.61992),  # 20
        (28.2685, 0.15, None),
        (17.7647, 3.0, 1.7626),
        (40.8192, 2.13, None),
        (101.8674, 1.5, 1.69979),
        (79.9427, d25, None),  # 25
        (0.0, d26, None),
        (138.1307, 1.5, 1.82017),
        (-140.4265, 0.7, None),
        (-18.3224, 0.9, 1.5343),
        (24.6924, 0.5, None),  # 30
        (41.1549, 2.13, 1.82017),
        (-104.2509, 2.5, None),
        (25.5225, 1.3, 1.72311),
        (20.6084, 2.8, 1.49845),
        (66.4713, 2.93, None),  # 35
        (57.7726, 2.3, 1.48915),
        (-47.2622, d37, None),
        (-321.5152, 1.8, 1.7762),
        (-112.872, 0.2, None),
        (35.6666, 3.0, 1.49845),  # 40
        (-40.1541, 0.15, None),
        (17.927, 4.0, 1.6052),
        (423.913, 0.8, 1.60718),
        (38.6021, 1.63, None),
        (-39.8677, 1.0, 1.85501),  # 45
        (36.6759, 1.8, 1.6052),
        (284.3932, d47, None),  # 47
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
