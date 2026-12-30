"""Double-pass Wynne-Dyson lens for flat panels, NA 0.18, the first pass, with elements for a small change of magnification. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 10.3763  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 7.0, 1.665386),  # 1
    (1999.9997, 1.0, None),
    (1999.9997, 6.0, 1.665386),
    (0.0, 112.0661, 1.665386),
    (0.0, 23.5396, 1.529831),  # 5
    (-127.2866, 143.5363, 1.672503),
    (-281.3477, 727.0806, None),
    (-1008.2385, -727.0806, "mirror"),
    (-281.3477, -143.5363, 1.672503),
    (-127.2866, -23.5396, 1.529831),  # 10
    (0.0, -100.1653, 1.665386),
    (0.0, -4.0, None),  # 12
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
