"""Miniature camera lens, 4 elements, 2.1 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-10.6809, 0.0634, -0.0236, -0.4712, 0.6335, 0.0),
    2: (0.0, 0.0339, 0.4368, -0.7526, 0.5575, 0.0),
    3: (-0.5019, 0.0711, 1.1464, -1.5466, 1.1668, 0.0),
    4: (3.6355, -0.1297, 0.3096, -0.2111, 0.0816, -0.00045),
    5: (0.0, 0.0806, -0.0413, 0.0898, -0.0452, 0.0),
    6: (-0.8953, 0.2024, 0.0368, -0.0363, 0.0153, 0.0),
    7: (-5.4234, -0.0529, -0.0591, 0.0553, -0.028, 0.0),
    8: (-3.277, -0.1549, 0.1043, -0.0478, 0.0068, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.2, 1.02, 1.54),  # 1
    (-1.02, 0.16, None),
    (-0.67, 0.3, 1.63),
    (-2.39, 0.05, None),
    (-1.89, 0.65, 1.53),  # 5
    (-0.77, 0.05, None),
    (1.13, 0.48, 1.53),
    (0.67, 0.42, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.36, None),  # 10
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
