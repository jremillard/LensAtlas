"""Lithography lens with a concave mirror for 157 nm, NA 0.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.624  # nm
STOP = 42
EPD = 1.0  # no value depends on it
DISTANCE = 134.0611  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -8.56936e-08, 2.46201e-12, -1.55668e-16, 9.43386e-21, -6.07941e-25, 2.17159e-29),
    8: (0.0, -1.69055e-07, 2.05649e-12, 2.6374e-15, -1.76419e-19, -5.01834e-24, 9.35851e-28),
    18: (0.0, 1.24311e-08, -6.4284e-14, 3.52871e-18, -1.74809e-22, 3.51815e-26, -3.53925e-30),
    22: (0.0, -2.43802e-08, -8.60903e-13, -1.80247e-17, -2.47315e-22, -6.90946e-29, -1.56721e-31),
    26: (0.0, -2.43802e-08, -8.60903e-13, -1.80247e-17, -2.47315e-22, -6.90946e-29, -1.56721e-31),
    36: (0.0, -5.26088e-09, 8.00291e-13, -2.02514e-16, 1.45524e-20, -5.76378e-25, -1.52735e-31),
    38: (0.0, 3.20217e-08, 4.27793e-13, -1.75553e-17, 8.55718e-22, -2.67846e-26, 4.75297e-31),
    41: (0.0, -1.46322e-08, 6.43322e-14, -2.51761e-17, 1.37244e-21, -2.75604e-26, 3.93456e-31),
    52: (0.0, -3.13761e-08, -8.78276e-13, 9.23919e-17, -1.30689e-20, 7.70494e-25, -2.28846e-29),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (262.9619, 50.0, 1.5593067),  # 1
    (-690.2912, 114.9165, None),
    (-599.9988, 18.0, 1.5593067),
    (-750.0, 1.0, None),
    (-3025.0, 27.9713, 1.5593067),  # 5
    (-244.8589, 43.6281, None),
    (114.5751, 28.3042, 1.5593067),
    (175.8195, 92.192, None),
    (-109.5355, 45.7658, 1.5593067),
    (997.5337, 10.1935, None),  # 10
    (-331.5471, 44.1807, 1.5593067),
    (-131.723, 43.683, None),
    (-1519.91, 38.6864, 1.5593067),
    (-166.0874, 44.0031, None),
    (508.0358, 27.8372, 1.5593067),  # 15
    (-487.9084, 8.7669, None),
    (265.5991, 22.9898, 1.5593067),
    (1561.963, 86.0, None),
    (0.0, -264.6314, "mirror"),
    (127.362, -20.0, 1.5593067),  # 20
    (702.6119, -31.1397, None),
    (164.9999, -27.0, 1.5593067),
    (422.8572, -43.0899, None),
    (196.5261, 43.0899, "mirror"),
    (422.8572, 27.0, 1.5593067),  # 25
    (164.9999, 31.1397, None),
    (702.6119, 20.0, 1.5593067),
    (127.362, 264.6314, None),
    (0.0, -85.0, "mirror"),
    (2164.9673, -24.7566, 1.5593067),  # 30
    (219.1763, -1.0, None),
    (-296.9471, -26.3606, 1.5593067),
    (1129.3092, -20.0736, None),
    (-243.2548, -28.2049, 1.5593067),
    (-1226.1325, -37.0789, None),  # 35
    (249.2995, -18.0, 1.5593067),
    (-367.2759, -192.0672, None),
    (800.0, -28.4116, 1.5593067),
    (247.6103, -30.2659, None),
    (-246.9554, -33.9672, 1.5593067),  # 40
    (-1000.0, -20.9789, None),
    (0.0, -5.0, None),
    (-420.5483, -47.2146, 1.5593067),
    (412.3925, -21.7678, None),
    (197.9152, -25.0, 1.5593067),  # 45
    (280.633, -1.0, None),
    (0.0, -27.1468, 1.5593067),
    (531.5277, -1.0, None),
    (-422.7241, -30.363, 1.5593067),
    (3025.0, -1.0, None),  # 50
    (-191.037, -31.1678, 1.5593067),
    (-674.8686, -1.0, None),
    (-128.0047, -34.6343, 1.5593067),
    (-583.8584, -7.3608, None),
    (-681.9357, -18.0, 1.5593067),  # 55
    (0.0, -20.0, None),  # 56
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
