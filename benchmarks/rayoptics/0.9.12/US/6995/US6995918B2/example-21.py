"""Lithography lens with four mirrors on one axis for 157 nm, 10 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.0  # nm
STOP = 17
EPD = 1.0  # no value depends on it
DISTANCE = 50.487  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.521478e-09, -8.451485e-14, 5.214505e-19, -2.685571e-23),
    3: (0.0, -3.993741e-08, 2.04428e-12, 1.954603e-14, 4.016803e-18),
    5: (4.706536, -4.082512e-08, -1.158264e-11, 7.155566e-15, -2.269483e-19),
    7: (0.0, -3.993741e-08, 2.04428e-12, 1.954603e-14, 4.016803e-18),
    8: (5.0, -3.971095e-09, -7.223454e-14, -1.084017e-18, 6.587792e-24),
    9: (0.0, -4.759165e-09, 1.313843e-14, 1.109392e-19, -1.230866e-24),
    11: (0.3289899, -3.56808e-10, -1.380316e-15, 1.016681e-20, -6.587533e-26),
    12: (0.0, -2.613402e-08, -9.19871e-13, -1.784868e-16, 2.018156e-20),
    14: (-4.0, -3.882997e-08, -1.433855e-12, -1.916913e-16, 4.859577e-22),
    16: (0.0, -2.613402e-08, -9.19871e-13, -1.784868e-16, 2.018156e-20),
    20: (0.0, -4.145601e-08, -2.245516e-12, -8.58523e-17, -7.21615e-21),
    22: (0.0, 1.029827e-08, -4.48249e-15, 1.152103e-17, 1.349052e-20),
    25: (0.0, 1.056111e-07, 8.819533e-12, 3.490901e-16, 2.003722e-20),
    26: (0.0, -3.282437e-08, 3.472717e-12, -3.391125e-16, -1.465019e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (248.654, 45.879, 1.56),  # 1
    (2498.279, 433.45, None),
    (-430.357, 17.451, 1.56),
    (1258.317, 2.793, None),
    (-320.814, -2.793, "mirror"),  # 5
    (1258.317, -17.451, 1.56),
    (-430.357, -170.466, None),
    (-566426.061, 200.71, "mirror"),
    (-1563.039, 37.005, 1.56),
    (-250.953, 361.172, None),  # 10
    (-765.976, -329.94, "mirror"),
    (244.884, -15.0, 1.56),
    (549.49, -6.231, None),
    (-701.208, 6.201, "mirror"),
    (549.49, 15.0, 1.56),  # 15
    (244.884, 283.488, None),
    (0.0, 46.6, None),
    (244.341, 23.507, 1.56),
    (57346.724, 0.1, None),
    (138.156, 28.77, 1.56),  # 20
    (561.247, 3.336, None),
    (145.732, 37.036, 1.56),
    (260.318, 4.99, None),
    (111.587, 15.0, 1.56),
    (70.79, 33.292, None),  # 25
    (75.408, 49.617, 1.56),
    (5689.128, 36.0, None),  # 27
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
