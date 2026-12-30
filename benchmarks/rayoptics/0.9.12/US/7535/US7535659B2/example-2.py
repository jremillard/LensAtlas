"""Miniature camera lens, 4 elements, 3.79 mm, f/3.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.27045, -0.0055276, -0.0062413, -0.013652, 0.0, 0.0),
    2: (2.5648, 0.077415, -0.058151, 0.0062833, 0.0, 0.0),
    3: (-29.163, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.11861, -0.061422, 0.07474, -0.017604, 0.0, 0.0),
    5: (26.279, -0.069558, 0.055422, -0.015347, 0.0, 0.0),
    6: (-2.6405, -0.076081, 0.061834, -0.018306, 0.010309, -0.0034207),
    7: (-0.63186, 0.10025, 0.023886, -0.0085644, -0.0046728, 0.0016782),
    8: (6.5165, -0.091097, 0.042945, -0.014603, 0.002009, -9.5835e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.816, 0.78, 1.5318),  # 1
    (-3.121, 0.1, None),
    (-6.808, 0.5, 1.583),
    (1.917, 0.32, None),
    (7.068, 1.17, 1.5318),  # 5
    (-1.08, 0.33, None),
    (-1.058, 0.55, 1.5318),
    (11.145, 0.3, None),
    (0.0, 0.3, 1.51633),
    (0.0, 0.396726, None),  # 10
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
