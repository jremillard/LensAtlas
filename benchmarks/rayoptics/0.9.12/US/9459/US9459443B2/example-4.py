"""Endoscope objective, 8 elements, 1 to 0.99 mm, f/3.739 to 3.736. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d9, d11
    1: (1.96471, 0.2825),
    2: (0.63955, 1.60767),
}


def rows(d9, d11):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.5967, 1.883),  # 1
        (1.7036, 0.7062, None),
        (0.0, 0.0448, None),
        (0.0, 0.8951, 1.518),
        (0.0, 0.2796, None),  # 5
        (-4.0284, 0.4485, 1.883),
        (8.3388, 0.1466, None),
        (3.5894, 1.1194, 1.92286),
        (-15.8261, d9, None),
        (-1.5081, 0.7401, 1.77529),  # 10
        (-2.0343, d11, None),
        (0.0, 0.0448, None),
        (7.3029, 0.9108, 1.50217),
        (-1.815, 0.3729, 1.95857),
        (-2.9271, 0.0298, None),  # 15
        (0.0, 0.0448, None),
        (9.1509, 0.9811, 1.5289),
        (-1.8128, 0.4475, 1.92286),
        (-2.8699, 0.7099, None),
        (0.0, 0.0448, None),  # 20
        (0.0, 0.0492, 1.53),
        (0.0, 5.3823, 1.72916),
        (0.0, 0.0149, 1.51),
        (0.0, 0.7459, 1.61062),
        (0.0, 0.2984, None),  # 25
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
