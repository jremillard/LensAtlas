"""Infrared projection lens, 5 elements, 1.55 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
STOP = 3
EPD = 0.078  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-5.65, 0.922, -0.633, -19.6, 203.0, -925.0, 1450.0, 0.0),
    2: (-19.0, 0.48, -4.93, 31.2, -676.0, 3540.0, 0.0, 0.0),
    4: (19.6, -0.722, 2.14, -39.5, 429.0, 0.0, 0.0, 0.0),
    5: (0.256, 0.206, 0.667, -2.17, 14.8, 0.0, 0.0, 0.0),
    6: (-0.897, 2.98, -2.71, -5.49, 10.7, 0.0, 0.0, 0.0),
    7: (-0.776, 0.765, 2.22, -3.22, -4.82, 11.1, 0.0, 0.0),
    8: (5.68, -1.79, -2.45, 14.2, -18.4, 10.4, -2.29, 0.0),
    9: (-1.99, -0.982, 3.75, -13.4, 23.7, -19.3, 6.02, 0.0),
    10: (-3.0, 1.53, -2.64, 2.42, -1.06, -0.000246, 0.157, -0.0363),
    11: (-99.0, 0.96, -3.41, 5.35, -4.7, 2.37, -0.649, 0.0757),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.926, 0.303, 1.6337),  # 1
    (1.554, 0.08, None),
    (0.0, 0.095, None),
    (-1.525, 0.361, 1.6337),
    (-0.632, 0.332, None),  # 5
    (-0.296, 0.355, 1.6337),
    (-0.401, 0.05, None),
    (-6.473, 0.54, 1.6337),
    (-0.581, 0.05, None),
    (-0.596, 0.423, 1.6337),  # 10
    (-11.895, 0.3, None),  # 11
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
