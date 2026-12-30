"""Lithography lens with two mirrors on one axis for 157 nm, 5 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.0  # nm
STOP = 27
EPD = 1.0  # no value depends on it
DISTANCE = 50.835  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 8.655896e-08, -1.231783e-12, 1.505671e-16, -1.994862e-20, 2.27464e-24, -9.987248e-29),
    4: (0.0, -2.107372e-08, 5.599304e-13, -3.486775e-17, 4.285967e-21, -2.059611e-25, 2.643547e-31),
    5: (0.0, 1.483901e-07, -9.64293e-12, -1.428407e-16, -3.220462e-19, 6.834179e-23, -3.369351e-27),
    7: (-0.1883904, 3.49216e-08, 2.674541e-13, -1.521679e-17, -4.13426e-20, 4.884293e-24, -2.923001e-28),
    9: (0.0, 1.483901e-07, -9.64293e-12, -1.428407e-16, -3.220462e-19, 6.834179e-23, -3.369351e-27),
    10: (0.0, -2.107372e-08, 5.599304e-13, -3.486775e-17, 4.285967e-21, -2.059611e-25, 2.643547e-31),
    12: (-3.641713, -1.337813e-08, 6.093453e-13, -2.932265e-17, 3.05697e-21, -1.866907e-25, 2.51689e-30),
    14: (0.0, -2.107372e-08, 5.599304e-13, -3.486775e-17, 4.285967e-21, -2.059611e-25, 2.643547e-31),
    16: (0.0, -1.271307e-08, 1.326186e-12, -6.548673e-17, 2.762947e-21, -7.218715e-26, 8.926086e-31),
    19: (0.0, -2.542101e-08, 1.51256e-12, -8.198475e-17, 3.416616e-21, -9.166937e-26, 1.136094e-30),
    22: (0.0, -1.103975e-07, 6.579457e-12, -1.251416e-16, -1.137648e-20, 3.47871e-24, -1.372775e-28),
    23: (0.0, -6.58406e-07, -9.731531e-11, -4.923089e-15, -1.676955e-18, 1.557766e-21, -4.766741e-25),
    26: (0.0, -2.178389e-07, -1.364187e-11, 1.018419e-14, -1.147459e-18, 1.658131e-22, 9.278455e-27),
    28: (0.0, -1.27424e-07, -3.607152e-11, 8.050135e-15, -1.032749e-18, 9.644428e-23, -4.735347e-27),
    31: (0.0, 6.891976e-08, 9.356366e-12, 3.785313e-16, 3.015742e-18, -7.985615e-22, 1.332556e-25),
    32: (0.0, -1.469212e-07, -7.704012e-12, -3.664705e-15, 3.44426e-18, -5.454904e-22, -8.938622e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (146.528, 21.763, 1.56),  # 1
    (279.1, 29.521, None),
    (-775.358, 24.514, 1.56),
    (-290.509, 319.054, None),
    (-127.746, 15.0, 1.56),  # 5
    (901.597, 15.068, None),
    (-165.915, -15.068, "mirror"),
    (901.597, -15.0, 1.56),
    (-127.746, -319.054, None),
    (-290.509, -24.514, 1.56),  # 10
    (-775.358, -2.093, None),
    (-1091.384, 2.093, "mirror"),
    (-775.358, 24.514, 1.56),
    (-290.509, 366.602, None),
    (-729.668, 23.975, 1.56),  # 15
    (-353.616, 16.059, None),
    (278.912, 36.728, 1.56),
    (1301.137, 10.0, None),
    (230.845, 40.089, 1.56),
    (858.078, 145.157, None),  # 20
    (-1139.792, 10.0, 1.56),
    (209.297, 153.235, None),
    (141.077, 10.0, 1.56),
    (77.386, 30.123, None),
    (291.198, 29.071, 1.56),  # 25
    (-210.751, 4.057, None),
    (0.0, 21.331, None),
    (204.073, 51.876, 1.56),
    (-109.376, 0.559, None),
    (220.52, 23.237, 1.56),  # 30
    (552.592, 4.737, None),
    (63.753, 26.644, 1.56),
    (-13602.898, 30.0, None),  # 33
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
