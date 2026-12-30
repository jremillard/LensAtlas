"""Lithography lens with a concave mirror, 193 nm, NA 0.4, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 25
EPD = 1.0  # no value depends on it
DISTANCE = 2.2  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (38.17, 10.0, 1.561),  # 1
    (76.72, 12.0, None),
    (142.94, 6.0, 1.561),
    (32.99, 11.7, None),
    (36.73, 10.0, 1.561),  # 5
    (-337.52, 6.5, None),
    (-51.05, 6.0, 1.561),
    (46.99, 34.6, None),
    (0.0, 30.3, None),
    (0.0, 69.6, None),  # 10
    (-87.27, 8.0, 1.561),
    (-177.44, 4.8, None),
    (-101.17, -4.8, "mirror"),
    (-177.44, -8.0, 1.561),
    (-87.27, -100.0, None),  # 15
    (0.0, -14.6, None),
    (36.36, -8.0, 1.561),
    (40.19, -1.0, None),
    (579.38, -6.0, 1.561),
    (39.93, -1.0, None),  # 20
    (280.59, -8.0, 1.561),
    (108.42, -1.0, None),
    (-140.91, -9.4, 1.561),
    (191.84, -32.9, None),
    (-92.51, -8.0, 1.561),  # 25
    (164.05, -1.0, None),
    (-58.31, -7.0, 1.561),
    (-427.83, -4.0, None),
    (43.79, -4.0, 1.561),
    (-1615.36, -3.0, None),  # 30
    (48.72, -8.2, 1.561),
    (43.49, -0.3, None),
    (-165.95, -8.2, 1.561),
    (82.87, -3.7, None),
    (43.1, -6.7, 1.561),  # 35
    (50.06, -1.0, None),
    (-75.16, -7.0, 1.561),
    (168.78, -1.0, None),
    (-21.81, -7.0, 1.561),
    (-17.17, -3.0, None),  # 40
    (-21.02, -8.0, 1.561),
    (-97.85, -1.0, None),
    (-17.8, -3.7, 1.561),
    (-13.1, -7.088241, None),  # 44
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
