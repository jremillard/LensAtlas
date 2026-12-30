"""Miniature camera lens, 3 elements, 2.83 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-6.6053, 1.1065, -2.7779, 9.5382, -20.583, 21.053),
    2: (6.3943, -0.1206, 0.8871, -7.2317, 26.998, -48.299),
    3: (30.0, -0.38566, 0.78652, -1.5453, -1.4492, 1.063),
    4: (-24.984, -0.53309, 1.4921, -2.3345, 1.9748, -0.71316),
    5: (-11.971, -0.24891, 0.14648, -0.012947, -0.011046, 0.0022871),
    6: (-18.355, -0.085743, -0.024501, 0.016543, -0.005474, 0.00090511),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.914, 0.65, 1.58913),  # 1
    (1.53, 0.26, None),
    (47.235, 0.5, 1.80518),
    (2.897, 0.25, None),
    (1.343, 0.8, 1.58913),  # 5
    (1.934, 0.3, None),
    (0.0, 0.4, 1.51633),
    (0.0, 0.186631, None),  # 8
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
