"""Catadioptric lithography lens for 217 nm, 4 times smaller, NA 0.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 217.0  # nm
STOP = 19  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 183.527  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 37.138, 1.53126),  # 1
    (-339.043, 0.5, None),
    (256.545, 17.073, 1.53126),
    (429.175, 155.427, None),
    (314.37, 15.0, 1.53126),  # 5
    (154.417, 504.109, None),
    (-236.577, 20.0, 1.48295),
    (-369.351, 266.233, None),
    (-799.568, -266.233, "mirror"),
    (-369.351, -20.0, 1.48295),  # 10
    (-236.577, -491.46, None),
    (-216.826, -35.0, 1.53126),
    (-536.198, -34.164, None),
    (-1123.93, -15.0, 1.48295),
    (-199.354, -119.805, None),  # 15
    (1488.012, -21.214, 1.53126),
    (1000.0, -880.0, None),
    (1143.371, 802.383, "mirror"),
    (222.215, 22.128, 1.48295),
    (-929.491, 0.5, None),  # 20
    (-1000.0, 7.5, 1.53126),
    (1221.49, 0.5, None),
    (116.974, 36.073, 1.48295),
    (1474.68, 7.516, None),
    (-407.993, 19.063, 1.53126),  # 25
    (852.73, 0.782, None),
    (1302.01, 19.232, 1.48295),
    (-376.27, 0.5, None),
    (145.377, 45.0, 1.53126),
    (66.088, 1.158, None),  # 30
    (71.786, 40.0, 1.48295),
    (2939.734, 15.769, None),  # 32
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
