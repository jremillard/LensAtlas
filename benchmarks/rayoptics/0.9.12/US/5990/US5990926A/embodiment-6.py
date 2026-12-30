"""Lithography lens for 248 nm, NA 0.6, embodiment 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 29
EPD = 1.0  # no value depends on it
DISTANCE = 100.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    30: (0.0, -1.81127e-08, 1.08199e-13, -2.98983e-18, -1.7414e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 12.5, 1.508379),  # 1
    (255.47664, 13.744932, None),
    (579.54107, 24.120539, 1.508379),
    (-296.97293, 0.5, None),
    (360.30213, 23.921751, 1.508379),  # 5
    (-518.0132, 0.5, None),
    (235.20616, 30.575786, 1.508379),
    (-337.0212, 0.528888, None),
    (196.1524, 26.07186, 1.508379),
    (96.11026, 23.742112, None),  # 10
    (-211.74969, 12.5, 1.508379),
    (116.25733, 24.318888, None),
    (-117.53209, 12.5, 1.508379),
    (358.01887, 50.364862, None),
    (0.0, 35.833599, 1.508379),  # 15
    (-159.69404, 0.5, None),
    (283.91436, 37.327486, 1.508379),
    (-420.55889, 0.5, None),
    (285.13866, 29.027762, 1.508379),
    (-1063.25179, 0.5, None),  # 20
    (144.16855, 41.101311, 1.508379),
    (103.83866, 37.28366, None),
    (-179.98749, 12.5, 1.508379),
    (200.31244, 28.121268, None),
    (-134.92586, 16.515898, 1.508379),  # 25
    (0.0, 19.038971, None),
    (-165.44424, 27.812632, 1.508379),
    (-131.30012, 15.0, None),
    (0.0, 53.792433, None),
    (500.80585, 38.09854, 1.508379),  # 30
    (-273.9814, 0.5, None),
    (190.01133, 44.447155, 1.508379),
    (0.0, 9.384077, None),
    (144.32353, 39.178462, 1.508379),
    (464.62668, 13.230201, None),  # 35
    (0.0, 19.014945, 1.508379),
    (776.69431, 55.495151, None),
    (74.82933, 34.114139, 1.508379),
    (162.0608, 4.889893, None),
    (-442.98277, 15.903481, 1.508379),  # 40
    (0.0, 15.0, None),  # 41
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
