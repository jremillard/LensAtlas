"""Infrared lens, 4 elements, 4.437 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.15275, -0.010141, 0.0028477, 0.0041395, -0.029832, 0.026228, 0.0),
    3: (-5.2423, 0.055191, -0.021654, -0.010322, 0.078199, 0.015643, 0.0),
    5: (-36.456, -0.0031672, -0.018133, -0.2103, 0.32802, -0.03603, 0.0),
    6: (1.4391, -0.015782, -0.10686, 0.29937, -0.50325, 0.43308, 0.0),
    7: (-33.566, -0.32793, 0.54027, -0.852, 0.80629, -0.41792, -0.005428),
    8: (-0.80934, 0.043562, -0.079936, 0.21179, -0.17691, 0.063594, -0.0099235),
    9: (-1.0649, -0.091622, 0.057737, -0.010913, 0.00049966, 3.3172e-05, 0.0),
    10: (2.6389, -0.10074, 0.036252, -0.010129, 0.0014882, -8.5898e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (1.311, 0.728, 1.5364),
    (2.361, 0.23, None),
    (0.0, 0.02, None),
    (3.989, 0.351, 1.6162),  # 5
    (4.911, 0.429, None),
    (-2.304, 0.477, 1.6162),
    (-1.737, 0.663, None),
    (-3.525, 0.596, 1.5364),
    (6.977, 0.895, None),  # 10
    (0.0, 0.21, 1.51),
    (0.0, 0.075, None),  # 12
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
