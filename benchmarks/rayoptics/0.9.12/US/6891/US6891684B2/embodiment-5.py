"""Macro lens, f/2.8, 12 elements, to life size, embodiment 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d12, d13, d18, d22
    1: (1e10, 1.96208, 8.04793, 22.04871, 0.80749, 41.6242),
    2: (94.672, 4.970468, 5.039448, 10.95185, 11.9044, 41.62515),
    3: (47.292, 9.207935, 0.802418, 0.804663, 22.05156, 41.62549),
}


def rows(d7, d12, d13, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (75.25994, 2.0, 1.806098),  # 1
        (21.42281, 9.71656, None),
        (184.06695, 4.0, 1.806098),
        (-54.01108, 0.15, None),
        (27.77456, 3.5, 1.696797),  # 5
        (-209.01663, 1.85, 1.84666),
        (111.5102, d7, None),
        (-499.73309, 1.4, 1.834807),
        (28.82495, 4.04915, None),
        (-30.01746, 1.4, 1.603112),  # 10
        (34.90119, 6.5, 1.785896),
        (-26.33523, d12, None),
        (0.0, d13, None),
        (841.21561, 3.0, 1.603112),
        (-50.93167, 0.15003, None),  # 15
        (60.02894, 5.0, 1.603112),
        (-35.42829, 1.8, 1.84666),
        (-311.03709, d18, None),
        (78.61014, 1.5, 1.719995),
        (26.64005, 2.24373, None),  # 20
        (26.92617, 3.0, 1.717362),
        (34.61848, d22, None),  # 22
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
