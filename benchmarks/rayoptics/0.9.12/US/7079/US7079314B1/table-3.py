"""Lithography lens for 158 nm with two mirrors, 4 times smaller, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.6  # nm
STOP = 22  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 111.6078  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -2.29218e-08, 9.4715e-13, -1.28922e-17, -1.90103e-21, -3.86976e-26, 0.0),
    3: (0.0, -1.08326e-08, 9.24937e-13, -3.26453e-17, -3.42966e-21, 1.32323e-26, 0.0),
    5: (0.495309, 4.86675e-08, 4.92347e-12, -6.0649e-17, 1.805e-19, -7.66603e-24, 1.3888e-27),
    7: (1.132286, 2.01e-08, 1.0216e-12, -2.09696e-17, 1.26536e-20, 4.29651e-25, -1.60033e-30),
    9: (0.495309, 4.86675e-08, 4.92347e-12, -6.0649e-17, 1.805e-19, -7.66603e-24, 1.3888e-27),
    11: (0.0, -1.08326e-08, 9.24936e-13, -3.26453e-17, -3.42966e-21, 1.32323e-26, 0.0),
    12: (0.0, -1.83262e-11, -2.46349e-13, 1.47599e-17, 1.82045e-21, -1.1579e-26, 0.0),
    13: (0.0, -1.08326e-08, 9.24936e-13, -3.26453e-17, -3.42966e-21, 1.32323e-26, 0.0),
    16: (0.0, 3.6186e-09, 8.93121e-15, 1.35118e-19, -7.35265e-24, 1.51108e-28, 0.0),
    19: (0.0, -6.66118e-09, -2.25767e-13, -7.90187e-20, -4.60596e-22, 2.10563e-26, -5.70908e-31),
    21: (0.0, 1.53241e-08, 6.10531e-13, 2.52256e-16, -1.50451e-21, 3.2667e-24, -1.32886e-28),
    23: (0.0, -2.67761e-08, 9.70828e-13, 1.17557e-16, 7.18106e-20, -1.62733e-23, 5.86684e-27),
    25: (0.0, -5.8869e-09, 4.61959e-13, 1.30813e-15, -8.49445e-20, -1.23125e-23, 2.90566e-27),
    27: (0.0, -8.62905e-08, -1.19006e-11, -1.24879e-15, -3.67913e-19, -4.51018e-23, 1.19726e-27),
    29: (0.111409, -3.93239e-08, -7.23984e-12, -6.79503e-15, -1.15217e-18, -7.63652e-23, 3.81047e-26),
    31: (0.0, 8.50436e-09, 1.26341e-11, 1.68625e-14, 7.82396e-18, -2.33726e-21, 3.33624e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (314.69351, 28.0, 1.56),  # 1
    (-934.659, 37.0, None),
    (-639.17871, 23.0, 1.56),
    (-318.93314, 245.76343, None),
    (-108.60441, 10.0, 1.56),  # 5
    (-2160.76276, 14.249561, None),
    (-165.34978, -14.249561, "mirror"),
    (-2160.76276, -10.0, 1.56),
    (-108.60441, -245.76343, None),
    (-318.93314, -23.0, 1.56),  # 10
    (-639.17869, -4.391997, None),
    (-1183.44883, 4.391997, "mirror"),
    (-639.17869, 23.0, 1.56),
    (-318.93314, 300.76342, None),
    (756.86009, 41.0, 1.56),  # 15
    (-412.30872, 15.942705, None),
    (382.45831, 36.0, 1.56),
    (2411.92028, 120.195566, None),
    (203.57233, 23.670903, 1.56),
    (174.15615, 417.834922, None),  # 20
    (164.52297, 20.0, 1.56),
    (746.82563, 20.284156, None),
    (93.5847, 23.0, 1.56),
    (256.99945, 21.338588, None),
    (-129.21983, 16.0, 1.56),  # 25
    (-219.48522, 1.0, None),
    (102.75126, 19.5, 1.56),
    (593.3668, 1.0, None),
    (83.17946, 18.815833, 1.56),
    (197.09247, 1.0, None),  # 30
    (110.23581, 43.599536, 1.56),
    (0.0, 9.1, None),  # 32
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


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
