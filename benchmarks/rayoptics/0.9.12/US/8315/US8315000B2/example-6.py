"""Miniature camera lens, 4 elements, 4.91 mm, f/2.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (1.93593, -0.026058, -0.00968466, -0.000952415, -0.00200758, 0.0),
    3: (1.18034, 0.00529555, 0.00306046, -0.00234041, 0.000156837, 0.0),
    4: (-20.0, -0.0414964, 0.0162918, -0.00124687, -0.000117536, 0.0),
    5: (-3.47888, -0.00991862, 0.00603017, 7.2058e-05, -0.000178463, 0.0),
    6: (-7.45472, 0.0329123, -0.00901053, 0.00201732, -0.000131554, 0.0),
    7: (-3.57546, -0.0188601, 0.00433752, -0.000380074, 1.3468e-05, 1.7109e-05),
    8: (0.622879, -0.0494008, 0.00613819, -0.000749483, 8.1075e-05, -4.869e-06),
    9: (-4.79668, -0.0251886, 0.0039691, -0.00057668, 4.6734e-05, -1.655e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (5.024, 1.13, 1.48749),
    (-2.429, 0.09, None),
    (4.877, 0.5, 1.6134),
    (1.779, 0.87, None),  # 5
    (-6.155, 1.37, 1.53175),
    (-1.52, 0.09, None),
    (5.094, 1.02, 1.53175),
    (1.352, 1.0, None),
    (0.0, 0.1, 1.5163),  # 10
    (0.0, 0.65, None),  # 11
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
