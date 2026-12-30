"""Miniature camera lens, 6 elements, 4.25 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2513, -0.011184, 0.051782, -0.25022, 0.71557, -1.3117, 1.5444, -1.1326, 0.47187, -0.085638),
    2: (0.8501, -0.043784, 0.18319, -0.362, 0.5961, -0.93667, 1.3322, -1.3467, 0.78162, -0.1965),
    3: (0.3549, -0.11388, 0.19106, -0.21074, -0.032807, 0.51666, -0.69159, 0.32866, 0.028481, -0.062094),
    4: (2.6788, -0.11689, -0.0018656, 0.20306, -1.0068, 2.0632, -2.1128, 0.637, 0.67058, -0.49591),
    5: (94.8898, -0.00097763, 0.086436, -0.75448, 3.3367, -9.004, 14.983, -15.041, 8.5525, -2.143),
    6: (-83.0008, -0.03368, 0.012347, 0.095261, -0.70547, 2.3616, -4.4596, 4.8266, -2.7598, 0.63442),
    7: (71.3057, -0.1564, -0.0075555, 0.15827, -0.66553, 1.4078, -1.4359, 0.36147, 0.44984, -0.27523),
    8: (-22.8549, -0.11128, -0.11278, 0.46103, -1.2177, 1.9487, -1.9765, 1.2839, -0.50157, 0.092201),
    9: (3.6181, 0.055757, -0.30663, 1.1007, -2.6069, 4.0393, -4.2218, 2.8469, -1.1087, 0.18754),
    10: (-1.3695, 0.06324, -0.14705, 0.35045, -0.44992, 0.34722, -0.1668, 0.048106, -0.0074574, 0.00046),
    11: (-7.6924, -0.0099404, 0.0032747, -0.001869, 0.0010433, -0.00033725, 6.5744e-05, -7.6814e-06, 4.9496e-07, -1.353e-08),
    12: (5.5286, -0.020594, 0.0021657, -0.0010021, 0.00041001, -0.00011587, 1.982e-05, -2.0602e-06, 1.2224e-07, -3.163e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6645, 0.6386, 1.55),  # 1
    (9.9268, 0.04, None),
    (3.2793, 0.2317, 1.67),
    (2.0456, 0.1677, None),
    (11.9923, 0.3647, 1.55),  # 5
    (-17.4092, 0.2098, None),
    (-9.2164, 0.3767, 1.67),
    (-171.5767, 0.3072, None),
    (-2.8772, 0.4456, 1.65),
    (-1.5782, 0.9849, None),  # 10
    (-2.3305, 0.3017, 1.54),
    (8.141, 0.2226, None),
    (0.0, 0.325, 1.52),
    (0.0, 0.3088, None),  # 14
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
