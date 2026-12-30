"""Miniature camera lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.657, 0.00783905, -0.00770433, 0.0171064, -0.0165701, 0.0, 0.0),
    3: (0.082, -0.0375783, -0.0283307, 0.00293728, -0.000260012, 0.0, 0.0),
    4: (0.649, -0.0507674, -0.0278035, 0.00614931, 0.0122851, 0.0, 0.0),
    5: (0.951, 0.000568456, 0.00636465, -0.0249656, 0.0355404, -0.00518466, 0.0),
    6: (14.872, 0.00201314, 0.00335717, 0.00208534, -0.0017682, 0.0, 0.0),
    7: (0.182, -0.0489104, -0.0335508, 0.0145463, 0.0, 0.0, 0.0),
    8: (-3.632, -0.0282201, 0.000672065, 0.0137424, -0.00393443, 0.0, 0.0),
    9: (0.0, -0.0352124, -0.00212477, 0.00416451, -0.000521474, 0.0, 0.0),
    10: (-10.231, -0.0578997, 0.0140719, -0.00332962, 0.000285041, 1e-06, -1e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.25, None),  # 1
    (1.776, 1.0, 1.53367),
    (-11.786, 0.06, None),
    (16.683, 0.35, 1.6142),
    (2.628, 0.72, None),  # 5
    (-4.883, 0.27, 1.617),
    (-19.594, 0.54, 1.524),
    (-1.038, 0.17, None),
    (-7.442, 0.51, 1.53367),
    (1.387, 0.6, None),  # 10
    (0.0, 0.3, 1.51633),
    (0.0, 0.53, None),  # 12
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
