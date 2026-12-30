"""Miniature camera lens, 4 elements, 4.608 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.769373396, -0.002536898, -0.012261241, -0.026981607, 0.024703563, -0.024502512),
    3: (3.178393447, -0.021123253, -0.030578332, 0.011072979, -0.001709723, -0.00390471),
    4: (0.0, -0.098939915, 0.008910474, 0.016588865, -0.004314961, 0.003368669),
    5: (-3.875315916, -0.021697245, 0.024025657, -0.000759005, 0.001669814, 0.000960425),
    6: (0.0, 0.023235673, -0.02456513, 0.004566098, 0.002261709, -0.001086173),
    7: (-0.544180791, 0.121669299, -0.054622542, 0.016503186, -0.001067954, -0.000117652),
    8: (-18.15615641, -0.070711947, -0.001487229, 0.00367362, -0.000154773, -9.29292e-05),
    9: (-3.935881495, -0.076327375, 0.020484091, -0.004670838, 0.000627873, -3.94422e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1, None),  # 1
    (2.488, 0.925, 1.53116),
    (-3.037, 0.1, None),
    (-28.484, 0.4, 1.58547),
    (2.099, 0.868, None),  # 5
    (-6.334, 1.137, 1.53116),
    (-1.31, 0.15, None),
    (2.066, 0.464, 1.53116),
    (0.872, 0.65, None),
    (0.0, 0.35, 1.5168),  # 10
    (0.0, 0.855, None),
    (0.0, -1.6e-05, None),  # 12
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
