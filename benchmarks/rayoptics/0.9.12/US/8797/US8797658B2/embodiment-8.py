"""Miniature camera lens, 3 elements, 2.59 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.80543, -0.21658, 0.60579, -6.0868, 15.561, -19.055, 0.0),
    2: (15.547, -0.27625, -0.59411, 2.1989, -8.0073, 8.9644, 0.0),
    4: (0.01959, -0.22458, 1.5482, -1.7047, 3.389, -11.143, 15.263),
    5: (-0.93933, -0.34954, 1.2794, -0.99347, 0.66786, -0.1941, -0.12358),
    6: (-2.391, -0.26365, 0.18296, -0.069434, 0.011689, 0.00017964, -0.00023055),
    7: (-1.8965, -0.3051, 0.19734, -0.076169, 0.014147, -0.00073411, -9.3955e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.642, 0.376, 1.544),  # 1
    (-4.74, -0.034, None),
    (0.0, 0.46, None),
    (-1.175, 0.423, 1.634),
    (-2.095, 0.493, None),  # 5
    (0.781, 0.385, 1.544),
    (0.803, 0.7, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.267, None),  # 9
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
