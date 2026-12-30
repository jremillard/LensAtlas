"""Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 20. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 23
EPD = 1.0  # no value depends on it
DISTANCE = 98.214  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    5: (0.0, 3.967358e-08, -3.864245e-12, 3.966438e-17, -3.558419e-20, 7.378869e-24, -5.305032e-28),
    10: (0.0, 1.997893e-07, -1.002364e-11, -7.614655e-16, -1.60915e-19, 5.840329e-23, -5.965041e-27),
    15: (0.0, 3.455575e-09, -7.722473e-13, 1.315998e-17, -2.730036e-22, 1.226431e-26, -5.374728e-31),
    22: (0.0, -1.853322e-08, -9.221953e-12, 1.109905e-16, 3.582375e-20, -5.440508e-24, 1.859686e-28),
    25: (0.0, 1.081702e-08, 2.252523e-13, 4.02252e-18, 3.297878e-23, -4.516028e-28, 1.86197e-32),
    28: (0.0, -6.543627e-09, -4.416705e-13, -4.129965e-18, -1.173134e-22, 2.636446e-27, -2.053727e-31),
    35: (0.0, 2.039958e-07, 1.023185e-12, -2.445114e-15, -2.255754e-18, 3.09613e-22, -1.399174e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 26.026, 1.5602),  # 1
    (-182.658, 1.0, None),
    (-2698.945, 14.661, 1.5602),
    (-306.331, 1.0, None),
    (274.751, 13.789, 1.5602),  # 5
    (949.145, 1.0, None),
    (273.833, 11.0, 1.5602),
    (140.49, 17.638, None),
    (-582.89, 11.0, 1.5602),
    (207.947, 18.628, None),  # 10
    (-226.022, 11.0, 1.5602),
    (235.468, 73.861, None),
    (826.269, 32.989, 1.5602),
    (-232.749, 1.0, None),
    (480.682, 30.232, 1.5602),  # 15
    (-377.116, 1.0, None),
    (350.466, 27.974, 1.5602),
    (-547.948, 58.535, None),
    (-577.129, 11.0, 1.5602),
    (159.547, 20.289, None),  # 20
    (-210.322, 11.0, 1.5602),
    (127.412, 106.55, None),
    (0.0, 28.4, None),
    (1512.402, 26.036, 1.5602),
    (-336.438, 4.111, None),  # 25
    (291.888, 38.182, 1.5602),
    (-1333.617, 109.565, None),
    (243.299, 38.039, 1.5602),
    (-1496.216, 1.0, None),
    (160.404, 31.231, 1.5602),  # 30
    (423.056, 1.0, None),
    (120.0, 40.969, 1.5602),
    (122.677, 3.894, None),
    (137.16, 39.075, 1.5602),
    (94.932, 39.112, None),  # 35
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
