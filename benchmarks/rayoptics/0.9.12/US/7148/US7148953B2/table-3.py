"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.25, table 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 404.7  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 3.7166  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 58.0, 1.572767),  # 1
    (0.0, 0.0, None),
    (0.0, 36.8922, 1.469613),
    (-93.765, 0.0, None),
    (-93.765, 55.7167, 1.569096),  # 5
    (-222.004, 0.0, None),
    (-222.004, 62.8024, 1.590643),
    (-212.509, 582.8725, None),
    (-800.247, -582.8725, "mirror"),
    (-212.509, -62.8024, 1.590643),  # 10
    (-222.004, 0.0, None),
    (-222.004, -55.7167, 1.569096),
    (-93.765, 0.0, None),
    (-93.765, -36.8922, 1.469613),
    (0.0, 0.0, None),  # 15
    (0.0, -58.0, 1.572767),
    (0.0, -3.7166, None),  # 17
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
