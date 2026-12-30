"""Miniature camera lens, 3 elements, 2.74 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.6412, -0.19489, 0.78253, -6.6972, 17.27, -19.055, 0.0),
    2: (3.6135, -0.16664, -0.67346, 3.0892, -8.8087, 8.9644, 0.0),
    4: (-0.80429, -0.051937, 0.56069, -1.1462, 3.6535, -11.143, 15.263),
    5: (15.144, -0.39382, 1.1392, -1.0642, 0.61384, -0.37815, 0.23648),
    6: (-3.3236, -0.21523, 0.18397, -0.074942, 0.01112, 0.00090852, -0.00034382),
    7: (-1.7129, -0.31534, 0.20775, -0.077168, 0.013616, -0.00081778, -6.4318e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.963, 0.524, 1.544),  # 1
    (-2.181, -0.08, None),
    (0.0, 0.43, None),
    (-1.174, 0.734, 1.607),
    (-5.858, 0.32, None),  # 5
    (0.834, 0.524, 1.544),
    (0.975, 0.5, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.455, None),  # 9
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
