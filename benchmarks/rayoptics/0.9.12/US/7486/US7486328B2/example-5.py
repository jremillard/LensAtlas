"""Miniature camera lens, 3 elements, 5.29 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.45556, 0.0027941, 0.0063467, -0.0039078, 0.0015145, -0.00023846),
    2: (-12.154, 0.0043903, -0.0060293, 0.0038119, 0.0, 0.0),
    4: (0.7941, 0.021032, -0.067442, 0.055445, -0.057686, 0.040773),
    5: (-3.0283, -0.12185, 0.061158, -0.027598, 0.0027601, 0.0010413),
    6: (11.544, -0.0049454, -0.0011705, 0.0010029, -0.00026534, 2.058e-05),
    7: (-12.34, -0.028511, 0.0048343, -0.00064832, 4.309e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.178, 1.1, 1.5318),  # 1
    (8.715, 0.24, None),
    (0.0, 1.0, None),
    (-1.621, 1.15, 1.5318),
    (-1.072, 0.1, None),  # 5
    (-20.849, 1.37, 1.583),
    (2.116, 0.5, None),
    (0.0, 0.5, 1.51633),
    (0.0, 0.836771, None),  # 9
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
