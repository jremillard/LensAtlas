"""Catadioptric lithography lens for 217 nm, 4 times smaller, NA 0.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 217.0  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 326.189  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 40.0, 1.53126),  # 1
    (-509.905, 0.5, None),
    (290.348, 57.79, 1.53126),
    (-302.026, 1.115, None),
    (-297.387, 15.0, 1.53126),  # 5
    (291.877, 584.373, None),
    (900.0, 30.0, 1.53126),
    (0.0, 50.0, None),
    (-225.015, 20.0, 1.53126),
    (-550.38, 155.364, None),  # 10
    (-714.562, -155.364, "mirror"),
    (-550.38, -20.0, 1.53126),
    (-225.015, -50.0, None),
    (0.0, -30.0, 1.53126),
    (900.0, -481.784, None),  # 15
    (-257.121, -35.0, 1.48295),
    (-306.348, -34.164, None),
    (-238.821, -15.0, 1.53126),
    (-202.203, -24.613, None),
    (-94514.655, -14.817, 1.53126),  # 20
    (1000.0, -965.156, None),
    (1192.217, 780.5, "mirror"),
    (239.014, 13.881, 1.48295),
    (701.943, 14.547, None),
    (-221.419, 40.0, 1.48295),  # 25
    (-252.472, 0.5, None),
    (138.449, 40.079, 1.48295),
    (-253.108, 0.5, None),
    (-249.34, 21.997, 1.53126),
    (313.176, 0.499, None),  # 30
    (335.839, 13.623, 1.48295),
    (22383.397, 0.5, None),
    (94.117, 45.0, 1.53126),
    (63.412, 4.289, None),
    (79.601, 40.0, 1.48295),  # 35
    (775.688, 26.439, None),  # 36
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
