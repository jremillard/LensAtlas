"""Catadioptric lithography lens 1:6 NA 1.3, water immersion, 193 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 52
EPD = 1.0  # no value depends on it
DISTANCE = 145.94546  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (129.5067, 3.297417e-08, 5.500704e-14, 6.229347e-19, -8.172163e-23, 1.08456e-27, 1.203985e-32, -3.711867e-37),
    19: (1.102358, -2.108264e-08, -4.785323e-13, -1.257926e-17, -1.258379e-22, -4.061811e-26, 2.042733e-30, -9.262486e-35),
    23: (-0.05735946, 3.096093e-08, 1.359473e-12, 5.79089e-17, 1.064632e-21, -1.427878e-26, -9.529667e-30, 1.28966e-33),
    27: (-0.05735946, 3.096093e-08, 1.359473e-12, 5.79089e-17, 1.064632e-21, -1.427878e-26, -9.529667e-30, 1.28966e-33),
    41: (0.1491604, -3.99872e-09, 1.165315e-13, -4.222672e-18, 6.52521e-22, -2.932342e-26, 2.234264e-31, 1.397471e-35),
    46: (-0.6748458, 3.981173e-09, 8.065036e-14, -4.459159e-19, 3.297952e-23, -5.241931e-29, 3.252312e-34, 1.200981e-37),
    50: (-0.8293088, 2.629535e-08, -2.446508e-14, -1.516995e-18, -3.173867e-22, 1.131857e-26, -1.516431e-31, 7.642264e-37),
    55: (-0.1646877, 8.027696e-09, -5.338898e-13, -6.351902e-19, 1.440657e-21, -4.741168e-26, 1.648924e-30, -2.164446e-35),
    58: (1.11529, -2.683821e-08, -7.764043e-12, 1.332891e-15, -2.073183e-19, 2.737199e-23, -1.861469e-27, 5.739376e-32),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-154.287, 15.0, 1.5609),  # 1
    (-196.67456, 1.0, None),
    (271.02074, 30.66734, 1.5609),
    (3307.51664, 1.0, None),
    (413.33733, 52.665, 1.5609),  # 5
    (-494.51307, 1.0, None),
    (195.58448, 41.17963, 1.5609),
    (596.5589, 1.0, None),
    (255.65356, 27.18086, 1.5609),
    (779.93188, 125.52779, None),  # 10
    (-279.35189, 15.0, 1.5609),
    (-519.58501, 42.92339, None),
    (-85.40352, 53.38301, 1.5609),
    (-99.37546, 1.0, None),
    (-448.36094, 36.61211, 1.5609),  # 15
    (-164.25892, 1.0, None),
    (2393.93825, 26.68106, 1.5609),
    (-397.60573, 1.0, None),
    (227.34498, 36.35167, 1.5609),
    (-1683.66137, 373.74735, None),  # 20
    (-143.15737, 19.5357, 1.5609),
    (-1119.01014, 27.5511, None),
    (-146.62325, 21.17304, 1.5609),
    (-472.87721, 28.24428, None),
    (-177.44307, -28.24428, "mirror"),  # 25
    (-472.87721, -21.17304, 1.5609),
    (-146.62325, -27.5511, None),
    (-1119.01014, -19.5357, 1.5609),
    (-143.15737, -274.51119, None),
    (0.0, 175.55596, "mirror"),  # 30
    (-1007.86975, 22.51471, 1.5609),
    (-350.68784, 1.31349, None),
    (2593.33387, 23.65495, 1.5609),
    (-731.02692, 15.16668, None),
    (567.38767, 23.7542, 1.5609),  # 35
    (23428.27016, 245.78935, None),
    (0.0, -135.18935, "mirror"),
    (-237.46337, -48.9427, 1.5609),
    (-345.85731, -111.6504, None),
    (417.56614, -16.35639, 1.5609),  # 40
    (-219.30461, -104.37575, None),
    (-290.48971, -22.94275, 1.5609),
    (-386.22049, -42.36333, None),
    (-335.82829, -45.51854, 1.5609),
    (-1059.6387, -5.0024, None),  # 45
    (-267.22081, -63.25321, 1.5609),
    (14661.61326, -62.02904, None),
    (285.1662, -23.32677, 1.5609),
    (651.16397, -1.0, None),
    (-280.63451, -37.42811, 1.5609),  # 50
    (-2186.11909, -10.40784, None),
    (0.0, -1.0, None),
    (-288.2153, -68.22077, 1.5609),
    (5967.10424, -1.0, None),
    (-186.83016, -57.59271, 1.5609),  # 55
    (-1369.28288, -1.0, None),
    (-90.93232, -41.79047, 1.5609),
    (-175.53158, -1.62165, None),
    (-85.37446, -46.16012, 1.5018),
    (0.0, -1.23285, 1.437),  # 60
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
