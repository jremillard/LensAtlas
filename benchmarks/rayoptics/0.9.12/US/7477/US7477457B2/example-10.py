"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.03 to 4.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.25  # no value depends on it

POSITIONS = {  # d3, d9, d15, d17
    1: (0.74, 11.18, 2.71, 2.64),
    2: (0.99, 3.27, 9.95, 2.99),
    3: (13.31, 0.898, 10.21, 2.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.000117638, -1.87398e-06, -1.21415e-08, 3.25687e-10),
    5: (0.0, 9.74365e-05, 1.86507e-05, -6.27883e-07, -6.71787e-09),
    9: (300.32, -0.000268737, -2.18216e-08, -4.79877e-08, 0.0),
    11: (0.0, -0.000941932, -1.82332e-05, -9.47875e-07, 1.96272e-07),
    12: (0.0, 0.000434113, -1.86904e-05, -3.97394e-07, 1.70317e-07),
    16: (0.0, 2.98825e-05, 7.00636e-06, -2.06857e-07, 3.0866e-09),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (21.929, 0.81, 1.94595),  # 1
        (15.886, 3.02, 1.83481),
        (87.11, d3, None),
        (-603.712, 0.82, 1.883),
        (5.962, 2.72, None),  # 5
        (108.526, 1.76, 2.10227),
        (-23.243, 0.16, None),
        (-17.863, 0.8, 1.883),
        (-201.302, d9, None),
        (0.0, 0.1, None),  # 10
        (5.737, 2.7, 1.58913),
        (-10.526, 0.1, None),
        (5.184, 1.42, 1.59201),
        (12.685, 0.8, 2.00069),
        (3.389, d15, None),  # 15
        (28.421, 2.07, 1.7433),
        (-19.743, d17, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.35, None),  # 21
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
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
