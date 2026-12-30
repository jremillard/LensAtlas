"""Projection lens, 7 elements, 5.193 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-78.2722, 2.707137e-05, -2.742295e-08, 1.452793e-11, -8.520586e-16),
    2: (-7.20955, 6.415367e-05, -4.696068e-08, -8.261424e-11, 7.961801e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (72.065, 5.52, 1.49),  # 1
    (22.487, 20.3, None),
    (-381.932, 1.84, 1.74),
    (14.974, 56.12, None),
    (30.988, 3.54, 1.72),  # 5
    (137.156, 24.29, None),
    (0.0, 5.88, None),
    (70.074, 4.21, 1.49),
    (-11.748, 1.98, 1.81),
    (-23.884, 13.54, None),  # 10
    (25.142, 1.38, 1.76),
    (13.696, 8.09, 1.49),
    (-22.802, 1.94, None),
    (0.0, 10.0, 1.52),
    (0.0, 3.0, None),  # 15
    (0.0, 3.0, 1.49),
    (0.0, 0.48, None),  # 17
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
