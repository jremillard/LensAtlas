"""Lithography lens with a mirror for 248 nm, 1:5, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it
DISTANCE = 109.938  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (905.902, 21.468, 1.50855),  # 1
    (-481.69, 6.199, None),
    (279.015, 40.0, 1.50855),
    (440.354, 108.173, None),
    (-474.219, 24.325, 1.50855),  # 5
    (207.011, 26.515, None),
    (147.32, 15.819, 1.50855),
    (139.408, 26.093, None),
    (206.314, 35.344, 1.50855),
    (-448.575, 9.545, None),  # 10
    (663.422, 10.0, 1.50855),
    (178.897, 97.008, None),
    (1331.306, 14.81, 1.50855),
    (-1438.568, 0.1, None),
    (158.964, 16.767, 1.50855),  # 15
    (140.896, 117.293, None),
    (0.0, 140.0, 1.50855),
    (0.0, 20.0, 1.50855),
    (-727.538, 7.5, None),
    (-354.636, -7.5, "mirror"),  # 20
    (-727.538, -20.0, 1.50855),
    (0.0, -85.0, 1.50855),
    (0.0, 85.0, "mirror"),
    (0.0, 1.028, None),
    (61.982, 9.584, 1.50855),  # 25
    (104.241, 0.231, None),
    (58.925, 4.902, 1.50855),
    (47.424, 5.638, None),
    (101.843, 7.511, 1.50855),
    (-755.266, 0.963, None),  # 30
    (-398.152, 19.613, 1.50855),
    (-477.463, 0.5, None),  # 32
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
print(json.dumps(out))
