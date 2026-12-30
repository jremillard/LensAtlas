"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.435, 193.3 nm, table 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.3  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 3.5  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 34.0, 1.501436),  # 1
    (0.0, 0.0, None),
    (0.0, 43.9936, 1.501436),
    (-137.984, 5.7288, None),
    (-116.193, 77.8, 1.560289),  # 5
    (-158.614, 13.8279, None),
    (-1852.115, 38.0, 1.501436),
    (-515.57, 1.5, None),
    (-3516.377, 38.0, 1.560289),
    (3090.388, 293.6497, None),  # 10
    (-543.13, -293.6497, "mirror"),
    (3090.388, -38.0, 1.560289),
    (-3516.377, -1.5, None),
    (-515.57, -38.0, 1.501436),
    (-1852.115, -13.8279, None),  # 15
    (-158.614, -77.8, 1.560289),
    (-116.193, -5.7288, None),
    (-137.984, -43.9936, 1.501436),
    (0.0, 0.0, None),
    (0.0, -34.0, 1.501436),  # 20
    (0.0, -3.5, None),  # 21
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
