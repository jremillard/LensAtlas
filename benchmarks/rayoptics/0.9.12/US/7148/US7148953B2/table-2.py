"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.2, table 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 404.7  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 4.6157  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 50.0, 1.619842),  # 1
    (0.0, 0.0, None),
    (0.0, 29.0446, 1.469613),
    (-90.043, 0.0, None),
    (-90.043, 137.1307, 1.550548),  # 5
    (-215.953, 579.2098, None),
    (-799.517, -579.2098, "mirror"),
    (-215.953, -137.1307, 1.550548),
    (-90.043, 0.0, None),
    (-90.043, -29.0446, 1.469613),  # 10
    (0.0, 0.0, None),
    (0.0, -50.0, 1.619842),
    (0.0, -4.6157, None),  # 13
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
