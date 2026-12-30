"""Miniature camera lens, 3 elements, 5.038 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (25.6578, -0.0651569, -0.06197, 0.00322834, -0.0917943, 0.0303517, 0.130271, -0.188547),
    3: (1.34723, -0.0289314, -0.0132113, -0.00812905, 0.0145408, -0.00242841, -0.00694103, 0.00293831),
    4: (-0.863825, 0.130469, -0.0472208, -0.0458781, 0.171, -0.190131, 0.100571, -0.0204289),
    5: (3.43006, 0.0171864, 0.0152386, 0.0102819, -0.00677267, -0.000227277, 0.000920742, -0.000170615),
    6: (-7.8682, -0.0096261, 0.000739677, 0.000203989, -6.48984e-05, 4.97891e-06, -7.77507e-08, -8.26887e-09),
    7: (1.62582, -0.0160072, 0.00182955, -0.000498787, 5.84831e-05, -3.22768e-06, 1.19122e-07, -7.79576e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.35, None),  # 1
    (4.89864, 1.1632, 1.60602),
    (-2.10663, 0.6586, None),
    (-0.95927, 0.9151, 1.58387),
    (-4.74767, 0.4043, None),  # 5
    (2.22455, 2.1242, 1.53116),
    (8.24416, 0.3, None),
    (0.0, 0.43, 1.51633),
    (0.0, 1.088988, None),  # 9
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
