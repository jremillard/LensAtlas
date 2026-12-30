"""Lithography lens for 193 nm with two concave mirrors, 4 times smaller, NA 0.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 38  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 10.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-71.38, 8.0, 1.561),  # 1
    (-61.85, 35.0, None),
    (231.03, 6.0, 1.561),
    (71.51, 35.0, None),
    (4288.57, 12.0, 1.561),  # 5
    (-77.96, 33.1, None),
    (552.21, 6.0, 1.561),
    (78.03, 170.0, None),
    (-140.25, 10.0, 1.561),
    (-215.61, 39.9, None),  # 10
    (-186.04, -39.9, "mirror"),
    (-215.61, -10.0, 1.561),
    (-140.25, -125.0, None),
    (16.54, -5.0, 1.561),
    (72.83, -0.3, None),  # 15
    (638.23, -10.0, 1.561),
    (33.2, -5.0, None),
    (23.16, -5.0, 1.561),
    (36.09, -0.3, None),
    (592.11, -11.0, 1.561),  # 20
    (56.28, -0.3, None),
    (-2342.59, -7.0, 1.561),
    (-97.46, -7.0, None),
    (363.12, -11.0, 1.561),
    (104.21, -0.5, None),  # 25
    (1285.64, -11.0, 1.561),
    (166.22, -0.3, None),
    (-116.73, -15.0, 1.561),
    (222.57, -50.0, None),
    (-945.64, -14.0, 1.561),  # 30
    (133.9, -8.0, None),
    (-172.29, -11.0, 1.561),
    (944.95, -0.5, None),
    (-99.77, -11.2, 1.561),
    (-319.67, -4.0, None),  # 35
    (143.57, -9.0, 1.561),
    (2409.53, -0.3, None),
    (-54.72, -10.0, 1.561),
    (-56.03, -5.0, None),
    (61.33, -4.0, 1.561),  # 40
    (-45.57, -1.5, None),
    (-50.21, -12.0, 1.561),
    (46.06, -0.3, None),
    (-26.02, -7.5, 1.561),
    (-113.79, -127.3, None),  # 45
    (130.37, -10.0, 1.561),
    (279.95, -35.9, None),
    (167.11, 35.9, "mirror"),
    (279.95, 10.0, 1.561),
    (130.37, 184.6, None),  # 50
    (102.7, 8.0, 1.561),
    (298.78, 0.5, None),
    (31.06, 8.0, 1.561),
    (30.01, 7.0, None),
    (56.85, 7.5, 1.561),  # 55
    (140.95, 5.0, None),
    (-92.02, 7.0, 1.561),
    (-103.29, 0.5, None),
    (24.55, 8.0, 1.561),
    (51.79, 12.0, None),  # 60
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
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
