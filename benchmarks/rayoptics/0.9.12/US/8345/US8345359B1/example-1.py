"""Miniature camera lens, 3 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.096  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (1.8794, 0.09388, 0.06468, -0.3279, 1.03631, -1.29737, 0.74675, 0.0),
    2: (12.5287, 0.34115, -0.77314, 2.32642, -4.50419, 5.11871, -6.30424, 0.0),
    4: (7.7234, -0.20554, -2.88745, 17.19915, -22.92991, -14.48691, -0.00074, 0.0),
    5: (-0.8699, 0.29495, -0.87881, 1.43884, -1.36889, 0.03947, 0.60115, 0.0),
    6: (-7.7193, -0.61534, 0.37065, -0.06025, -0.0287, 0.05088, -0.03027, 0.00547),
    7: (-3.8831, -0.37384, 0.26114, -0.12224, 0.03296, -0.00508, 0.00136, -0.00035),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.665, 0.518, 1.59),  # 1
    (2.875, 0.216, None),
    (0.0, 0.185, None),
    (-3.095, 1.274, 1.55),
    (-0.597, 0.051, None),  # 5
    (1.671, 0.372, 1.59),
    (0.606, 0.546, None),
    (0.0, 0.61, 1.517),
    (0.0, 0.05, None),  # 9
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
