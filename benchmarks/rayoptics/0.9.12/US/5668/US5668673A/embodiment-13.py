"""Catadioptric lithography lens for 217 nm, 4 times smaller, NA 0.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 217.0  # nm
STOP = 21  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 195.426  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 28.24, 1.53126),  # 1
    (-357.547, 0.1, None),
    (230.557, 40.0, 1.53126),
    (511.28, 127.69, None),
    (878.395, 15.0, 1.53126),  # 5
    (147.119, 30.0, None),
    (-460.235, 21.395, 1.53126),
    (-331.076, 503.034, None),
    (-249.818, 20.0, 1.53126),
    (-339.471, 197.664, None),  # 10
    (-788.338, -197.664, "mirror"),
    (-339.471, -20.0, 1.53126),
    (-249.818, -476.065, None),
    (-190.475, -35.0, 1.53126),
    (-519.43, -34.164, None),  # 15
    (-5178.591, -15.0, 1.48295),
    (-168.466, -237.584, None),
    (210.704, -9.79, 1.53126),
    (200.0, -800.1, None),
    (1107.209, 800.1, "mirror"),  # 20
    (198.147, 14.809, 1.48295),
    (372.888, 0.1, None),
    (129.33, 25.653, 1.53126),
    (557.405, 0.1, None),
    (444.552, 14.301, 1.48295),  # 25
    (-3249.866, 7.298, None),
    (-295.228, 8.0, 1.53126),
    (206.396, 0.1, None),
    (206.202, 25.53, 1.48295),
    (-284.38, 0.1, None),  # 30
    (141.752, 45.0, 1.53126),
    (72.518, 1.447, None),
    (80.818, 40.0, 1.53126),
    (-1726.119, 15.0, None),  # 34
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
