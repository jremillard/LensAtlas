"""Zoom lens, 24 elements, 103 to 388 mm, f/4.62 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d15, d20, d34, d37, d41
    1: (1.5, 1.72737, 52.98546, 1.5, 4.39779, 6.00747, 28.96054),
    2: (55.93241, 14.90241, 26.26922, 12.04177, 6.91374, 3.80747, 31.64459),
    3: (85.52165, 28.51234, 1.5, 2.38454, 2.0, 11.26079, 49.92152),
}


def rows(d2, d8, d15, d20, d34, d37, d41):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (192.8854, 6.0, 1.48749),  # 1
        (-750.1515, d2, None),
        (61.9299, 8.3, 1.43385),
        (-300.7596, 0.457, None),
        (-376.386, 1.8, 1.834),  # 5
        (73.6276, 0.2, None),
        (62.1468, 6.9, 1.43385),
        (-617.4323, d8, None),
        (-294.0488, 1.3, 1.49782),
        (71.457, 3.656, None),  # 10
        (-159.4445, 1.3, 1.72916),
        (48.2238, 4.706, 2.0509),
        (-538.4773, 2.022, None),
        (-102.0759, 1.3, 1.6968),
        (93.1021, d15, None),  # 15
        (88.589, 4.653, 1.59319),
        (-103.6498, 0.2, None),
        (111.6169, 1.4, 1.95),
        (41.2387, 5.254, 1.59319),
        (-2808.9377, d20, None),  # 20
        (38.6339, 3.547, 1.738),
        (94.6995, 3.719, None),
        (-68.9596, 1.2, 1.48749),
        (-132.6897, 4.717, None),
        (0.0, 2.189, None),  # 25
        (-425.1177, 2.506, 1.74152),
        (-71.9852, 0.2, None),
        (-274.8647, 1.2, 1.95981),
        (39.6346, 2.66, None),
        (62.6805, 5.213, 1.6779),  # 30
        (-35.4953, 1.1, 1.834),
        (-131.2644, 1.0, None),
        (65.3831, 2.403, 1.80261),
        (212.9654, d34, None),
        (92.1132, 2.938, 1.83898),  # 35
        (-119.026, 1.1, 1.76991),
        (34.6476, d37, None),
        (460.6463, 4.106, 1.60342),
        (-42.7661, 3.435, None),
        (-36.8112, 1.1, 1.76385),  # 40
        (276.1876, d41, None),
        (-596.8666, 4.458, 1.58553),
        (-59.0675, 0.2, None),
        (-144.8232, 1.5, 1.48749),
        (250.0331, 33.0, None),  # 45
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
