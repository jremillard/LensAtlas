"""Lithography lens with a beam splitter and a concave mirror for 157 nm, NA 0.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.63  # nm
STOP = 30
EPD = 1.0  # no value depends on it
DISTANCE = 35.442  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, 6.79e-09, 1.43e-13, 3.37e-18, 3.89e-23, 0.0, 0.0),
    20: (0.0, -1.98e-08, 2.45e-12, -7.82e-17, 5.18e-21, -1.63e-26, -1.04e-29),
    22: (0.0, -5.02e-10, -1.02e-12, -4.11e-17, 5.56e-21, -1.58e-24, 0.0),
    31: (0.0, 2.13e-08, -4.19e-12, 6.56e-16, -5.8e-20, 2.93e-24, 0.0),
    33: (0.0, -5.77e-08, 3.12e-12, -6.22e-16, 5.56e-20, -3.26e-24, -3.99e-29),
    36: (0.0, -4.68e-08, 3.75e-12, 6.37e-16, -1.42e-19, 6.45e-24, 0.0),
    40: (0.0, -1.84e-07, -1.96e-11, -5.18e-16, 4.29e-19, -8.45e-23, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-136.4043, 15.0, 1.55841),  # 1
    (-136.4127, 30.561, None),
    (-148.1696, 15.611, 1.55841),
    (496.3223, 27.462, None),
    (-6515.4006, 40.0, 1.55841),  # 5
    (-175.9965, 0.7, None),
    (-217.2231, 22.309, 1.55841),
    (-402.0377, 3.157, None),
    (1094.4566, 39.559, 1.55841),
    (-366.1274, 0.7, None),  # 10
    (-606.9599, 21.178, 1.55841),
    (-344.2934, 125.0, None),
    (0.0, -125.0, "mirror"),
    (-256.8607, -35.242, 1.55841),
    (-1073.3629, -0.7, None),  # 15
    (-238.0238, -40.0, 1.55841),
    (-10795.1914, -18.391, None),
    (-598.3939, -15.331, 1.55841),
    (-183.3664, -22.55, None),
    (-3632.8802, -15.0, 1.55841),  # 20
    (-124.0037, -36.596, None),
    (334.4845, -15.0, 1.55841),
    (-351.348, -11.495, None),
    (0.0, -259.916, 1.55841),
    (0.0, -21.739, None),  # 25
    (453.7818, 21.739, "mirror"),
    (0.0, 129.958, 1.55841),
    (0.0, -129.958, "mirror"),
    (0.0, -2.5, None),
    (0.0, -10.611, None),  # 30
    (441.3057, -20.0, 1.55841),
    (-1362.4398, -0.7, None),
    (-137.4273, -33.622, 1.55841),
    (-802.6309, -10.323, None),
    (1035.8108, -24.037, 1.55841),  # 35
    (3460.0271, -0.7, None),
    (-180.4152, -20.0, 1.55841),
    (-142.5835, -0.7, None),
    (-85.8684, -24.909, 1.55841),
    (-420.7458, -0.7, None),  # 40
    (-121.5434, -20.0, 1.55841),
    (-170.3607, -0.7, None),
    (-88.9044, -52.562, 1.55841),
    (-1435.4203, -4.158, None),  # 44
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
