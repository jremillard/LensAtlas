"""Zoom lens, 19 elements, 10.4 to 99.8 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.52  # no value depends on it

POSITIONS = {  # d7, d12, d15, d34
    1: (1.49, 62.69, 2.15, 5.810951),
    2: (58.21, 6.69, 1.43, 5.814748),
}


def rows(d7, d12, d15, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (-696.661, 5.29, 1.81265),  # 1
        (172.951, 15.58, 1.60548),
        (-193.102, 0.23, None),
        (154.848, 8.76, 1.60548),
        (0.0, 0.23, None),  # 5
        (66.583, 9.89, 1.60548),
        (141.636, d7, None),
        (87.651, 2.02, 1.71615),
        (22.618, 8.99, None),
        (-34.228, 2.02, 1.71615),  # 10
        (25.905, 7.01, 1.81265),
        (283.385, d12, None),
        (-33.968, 1.55, 1.76651),
        (43.779, 3.83, 1.81265),
        (0.0, d15, None),  # 15
        (0.0, 2.0, None),
        (-85.222, 4.22, 1.64419),
        (-37.866, 0.16, None),
        (249.326, 10.92, 1.56181),
        (-14.272, 1.5, 1.63004),  # 20
        (-38.531, 38.0, None),
        (-53.46, 5.35, 1.63004),
        (-26.056, 0.15, None),
        (-43.066, 1.5, 1.83932),
        (27.668, 10.39, 1.50014),  # 25
        (-47.391, 0.15, None),
        (44.565, 6.44, 1.60718),
        (-154.231, 0.15, None),
        (94.145, 2.0, 1.83932),
        (49.448, 2.0, None),  # 30
        (41.143, 5.61, 1.62286),
        (-670.649, 5.0, None),
        (0.0, 50.0, 1.51825),
        (0.0, d34, None),  # 34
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
