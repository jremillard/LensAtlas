"""Lithography lens with a concave mirror, 193 nm, NA 0.6, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 33
EPD = 1.0  # no value depends on it
DISTANCE = 2.2  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (43.62, 8.0, 1.561),  # 1
    (319.17, 12.6, None),
    (-250.41, 6.0, 1.561),
    (42.75, 11.7, None),
    (1371.37, 10.0, 1.561),  # 5
    (-83.0, 7.3, None),
    (-46.47, 6.0, 1.561),
    (73.09, 5.0, None),
    (0.0, 40.0, 1.561),
    (0.0, 60.7, None),  # 10
    (-78.96, 7.2, 1.561),
    (-145.84, 4.3, None),
    (-92.7, -4.3, "mirror"),
    (-145.84, -7.2, 1.561),
    (-78.96, -60.7, None),  # 15
    (0.0, -40.0, 1.561),
    (0.0, -40.0, None),
    (48.19, -6.0, 1.561),
    (39.43, -1.0, None),
    (-99.65, -10.0, 1.561),  # 20
    (69.37, -1.0, None),
    (82.13, -6.0, 1.561),
    (95.92, -1.0, None),
    (-426.51, -8.4, 1.561),
    (155.92, -32.9, None),  # 25
    (-65.87, -7.0, 1.561),
    (861.0, -1.0, None),
    (-45.43, -6.0, 1.561),
    (-144.51, -6.0, None),
    (47.72, -3.6, 1.561),  # 30
    (-69.88, -4.3, None),
    (139.82, -6.2, 1.561),
    (63.75, -3.3, None),
    (-164.2, -7.2, 1.561),
    (61.66, -3.7, None),  # 35
    (35.4, -6.7, 1.561),
    (42.77, -1.0, None),
    (-194.25, -8.0, 1.561),
    (64.0, -1.0, None),
    (-21.24, -5.7, 1.561),  # 40
    (-16.45, -1.5, None),
    (-17.66, -9.0, 1.561),
    (-103.14, -0.5, None),
    (-60.8, -3.7, 1.561),
    (-40.36, -7.121298, None),  # 45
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
