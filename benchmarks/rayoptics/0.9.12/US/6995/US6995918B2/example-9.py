"""Lithography lens with two mirrors on one axis for 157 nm, 5 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.0  # nm
STOP = 27
EPD = 1.0  # no value depends on it
DISTANCE = 51.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 5.530494e-08, 1.163655e-12, -6.282393e-17, -2.629751e-21, 6.200738e-25, -2.301378e-29),
    4: (0.0, -1.892175e-08, 4.266967e-13, 1.121436e-17, -3.030043e-21, 1.63918e-25, -3.981772e-30),
    5: (0.0, 1.663615e-07, 9.890835e-12, -1.309392e-15, 6.427099e-19, -2.79676e-22, 4.335286e-26),
    7: (0.0009165216, 2.675984e-08, 1.316128e-12, 2.694592e-17, -3.337487e-20, -4.892624e-24, 1.49494e-27),
    9: (0.0, 1.663615e-07, 9.890835e-12, -1.309392e-15, 6.427099e-19, -2.79676e-22, 4.335286e-26),
    10: (0.0, -1.892175e-08, 4.266967e-13, 1.121436e-17, -3.030043e-21, 1.63918e-25, -3.981772e-30),
    12: (5.0, -9.389111e-09, 1.539504e-13, 9.799722e-18, -2.247802e-21, 1.259049e-25, -3.392339e-30),
    14: (0.0, -1.892175e-08, 4.266967e-13, 1.121436e-17, -3.030043e-21, 1.63918e-25, -3.981772e-30),
    16: (0.0, 1.255592e-08, -3.238808e-13, 5.818116e-17, -7.054083e-21, 4.425044e-25, -1.068897e-29),
    17: (0.0, 4.718829e-09, -5.145083e-13, 7.657683e-17, -9.189123e-21, 5.661917e-25, -1.358877e-29),
    22: (0.0, -1.928999e-07, -1.154247e-11, 4.702416e-17, -5.121045e-20, 6.968981e-24, -1.633272e-27),
    23: (0.0, -3.03532e-07, -1.933933e-11, -2.138991e-15, -4.900557e-19, 6.415923e-23, -3.092374e-26),
    26: (0.0, 2.223625e-08, 5.913986e-12, -1.487766e-16, 4.859942e-20, -3.316785e-24, 1.932364e-28),
    28: (0.0, 1.714079e-08, 1.881607e-12, -6.712043e-16, 5.005422e-20, -2.32066e-24, 6.485526e-29),
    31: (0.0, -1.372556e-08, 7.658069e-11, -5.82811e-15, 1.273953e-18, -4.331702e-23, 6.899488e-27),
    32: (0.0, -5.643649e-07, 1.451319e-11, -6.462196e-16, -8.490119e-19, 2.192732e-22, -3.846738e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1815.127, 22.814, 1.56),  # 1
    (-265.701, 23.3, None),
    (1292.112, 34.549, 1.56),
    (-329.343, 239.736, None),
    (-126.569, 15.0, 1.56),  # 5
    (1807.475, 23.6, None),
    (-187.707, -23.6, "mirror"),
    (1807.475, -15.0, 1.56),
    (-126.569, -239.736, None),
    (-329.343, -34.549, 1.56),  # 10
    (1292.112, -3.3, None),
    (-816.892, 3.3, "mirror"),
    (1292.112, 34.549, 1.56),
    (-329.343, 292.223, None),
    (2351.512, 15.834, 1.56),  # 15
    (-927.736, 0.1, None),
    (304.902, 27.947, 1.56),
    (1478.904, 10.0, None),
    (218.515, 27.908, 1.56),
    (527.237, 169.549, None),  # 20
    (278.804, 10.0, 1.56),
    (96.885, 178.224, None),
    (-147.17, 10.0, 1.56),
    (2898.421, 31.011, None),
    (415.702, 30.726, 1.56),  # 25
    (-182.24, 9.109, None),
    (0.0, 45.578, None),
    (190.492, 37.309, 1.56),
    (-267.624, 7.977, None),
    (95.129, 41.064, 1.56),  # 30
    (116.21, 15.986, None),
    (91.034, 43.273, 1.56),
    (-411.423, 30.3, None),  # 33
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
