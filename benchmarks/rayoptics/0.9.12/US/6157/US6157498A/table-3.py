"""Lithography lens with a concave mirror, 193 nm, NA 0.6, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 48
EPD = 1.0  # no value depends on it
DISTANCE = 60.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    26: (0.0, -1.62401e-11, -1.17682e-16, -1.23567e-20, 2.74232e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (0.0, 30.0, None),
    (0.0, 0.0, None),
    (0.0, 80.009, None),
    (0.0, 0.0, None),  # 5
    (0.0, 21.110201, None),
    (1363.11994, 36.0, 1.50138),
    (-404.99434, 279.630676, None),
    (1408.9335, 13.5, 1.56019),
    (376.6577, 116.466055, None),  # 10
    (906.81981, 27.0, 1.56019),
    (-1332.26491, 154.962803, None),
    (0.0, 175.635036, None),
    (-249.08892, 13.5, 1.56019),
    (-3128.27181, 63.0, None),  # 15
    (-401.41197, -63.0, "mirror"),
    (-3128.27181, -13.5, 1.56019),
    (-249.08892, -175.635036, None),
    (0.0, -154.962803, None),
    (-1332.26491, -27.0, 1.56019),  # 20
    (906.81981, -116.466055, None),
    (376.6577, -13.5, 1.56019),
    (1408.9335, -279.630076, None),
    (-404.99434, -36.0, 1.50138),
    (1363.11994, -21.110201, None),  # 25
    (0.0, 0.0, "mirror"),
    (0.0, 0.0, None),
    (0.0, 0.0, None),
    (0.0, 0.0, None),
    (0.0, 0.0, None),  # 30
    (0.0, 130.0, None),
    (2229.03311, 24.0, 1.56019),
    (408.22661, 3.0, None),
    (569.14187, 27.0, 1.50138),
    (-444.32289, 4.5, None),  # 35
    (1784.92158, 21.6, 1.56019),
    (-2577.16606, 10.722977, None),
    (-343.44849, 21.6, 1.56019),
    (1202.96387, 12.859591, None),
    (1625.87851, 47.0, 1.50138),  # 40
    (-195.20517, 2.412834, None),
    (-193.18029, 31.5, 1.56019),
    (-1287.21632, 0.1, None),
    (730.56017, 31.5, 1.50138),
    (-2127.69381, 556.238917, None),  # 45
    (2508.51186, 36.0, 1.56019),
    (-1178.02445, 162.01254, None),
    (0.0, 39.867585, None),
    (303.62383, 27.0, 1.56019),
    (440.67155, 1.134, None),  # 50
    (249.11054, 45.0, 1.50138),
    (3674.25611, 17.045914, None),
    (-543.69897, 75.04859, 1.56019),
    (-781.60219, 0.461446, None),
    (611.86734, 29.284957, 1.50138),  # 55
    (-4354.55637, 0.330733, None),
    (142.52792, 62.831346, 1.56019),
    (128.33358, 13.206846, None),
    (142.57235, 40.662754, 1.56019),
    (754.18207, 3.78, None),  # 60
    (-1327.11593, 20.412, 1.56019),
    (531.69413, 1.727935, None),
    (375.03771, 28.020164, 1.56019),
    (779.50239, 2.026905, None),
    (283.45101, 25.490979, 1.56019),  # 65
    (4863.26742, 15.0, None),  # 66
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
