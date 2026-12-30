"""Catadioptric lithography lens, 4 times smaller, NA 0.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 179.407  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (3465.978, 30.0, 1.501),  # 1
    (-528.018, 0.1, None),
    (261.503, 31.759, 1.501),
    (390.0, 316.878, None),
    (-354.698, 17.0, 1.501),  # 5
    (255.219, 11.599, None),
    (1186.851, 25.883, 1.501),
    (-281.461, 580.467, None),
    (-766.948, -589.21, "mirror"),
    (243.085, -14.0, 1.501),  # 10
    (3114.038, -50.454, None),
    (-3513.309, -22.0, 1.501),
    (253.255, -8.618, None),
    (169.996, -20.0, 1.501),
    (230.045, -270.073, None),  # 15
    (642.51, -23.0, 1.501),
    (1268.362, -277.914, None),
    (659.079, 277.914, "mirror"),
    (1268.362, 23.0, 1.501),
    (642.51, 208.073, None),  # 20
    (340.589, 16.5, 1.501),
    (-716.211, 0.5, None),
    (150.058, 26.0, 1.501),
    (-323.551, 1.32, None),
    (-261.398, 9.0, 1.501),  # 25
    (209.855, 0.5, None),
    (108.115, 34.184, 1.501),
    (-724.878, 0.5, None),
    (469.777, 9.0, 1.501),
    (70.411, 1.4, None),  # 30
    (77.096, 34.266, 1.501),
    (-720.0, 15.1, None),  # 32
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
