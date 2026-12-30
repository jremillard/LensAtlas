"""Miniature camera lens, 4 elements, 5.74 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.93518, -0.0228495, -0.0364285, 0.004775, -0.0373734),
    3: (-1.4849, -0.0846636, -0.0170004, 0.0147367, -0.0134475),
    4: (-2.09366, -0.0438542, 0.107912, -0.0580549, 0.0168042),
    5: (-1.10606, 0.0581023, 0.0273736, -0.0081519, 0.00170229),
    6: (-12.3588, -0.00799009, -0.00621774, 0.000733792, -0.000323767),
    7: (196.932, 0.00274421, -0.0002751, -0.000464186, 4.92294e-05),
    8: (-0.537875, -0.0029656, 0.00434754, 9.14878e-06, -2.1523e-05),
    9: (-0.49589, -0.00278017, -0.000221654, 8.12402e-05, -1.44185e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.17, None),  # 1
    (2.966, 1.15, 1.4918),
    (-1.983, 0.52, None),
    (-0.789, 0.7, 1.5855),
    (-2.197, 0.1, None),  # 5
    (2.394, 0.85, 1.5247),
    (37.71, 0.89, None),
    (-2.305, 1.8, 1.5247),
    (-3.148, 1.3, None),  # 9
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
