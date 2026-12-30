"""Camera lens, 8 elements, 16.567 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.82  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-7.64, 0.00217, -9.41e-05, 8.83e-06, 1.33e-07, -1.82e-07, 2.75e-08, -2.02e-09, 7.55e-11, -1.14e-12),
    3: (4.74, 0.000576, -0.000132, 4e-05, -6.81e-06, 6.48e-07, -2.3e-08, -1.11e-09, 1.24e-10, -3.05e-12),
    7: (1.02, -0.000327, -0.000598, 5.98e-05, 7.18e-05, -5.7e-05, 1.82e-05, -3.14e-06, 2.87e-07, -1.11e-08),
    8: (0.617, 0.00941, -0.00314, 0.000909, -0.000259, 6.37e-05, -1.13e-05, 1.33e-06, -9.2e-08, 2.75e-09),
    9: (2.41, -0.000207, 0.000176, 2.78e-05, 1.27e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.66, -0.00882, 0.000284, 0.00507, -0.00507, 0.00279, -0.000933, 0.000188, -2.09e-05, 9.88e-07),
    11: (46.6, -0.0035, 2.84e-05, 0.000202, -5e-05, -3.61e-06, 0.0, 0.0, 0.0, 0.0),
    12: (34.6, 0.00333, 4.53e-05, -0.000134, -1.53e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (44.4, 0.00335, 0.0012, -0.000636, 3.09e-05, 1.99e-05, -3.84e-06, 2.95e-07, -1.07e-08, 1.51e-10),
    14: (-1.74, 0.00615, -0.00104, 3.01e-05, -4.17e-05, 4.9e-06, 1.63e-06, -3.58e-07, 2.47e-08, -5.81e-10),
    15: (0.0, -0.00476, -0.00122, 3.4e-06, 8.52e-06, -3.18e-07, 0.0, 0.0, 0.0, 0.0),
    16: (4.7, -0.0136, 0.000691, -3.99e-05, 8.84e-07, 5.36e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (8.418, 1.3, 1.536),
    (12.226, 1.15, None),
    (0.0, 3.2, 1.931),
    (0.0, 3.2, 1.931),  # 5
    (0.0, 3.3, None),
    (4.055, 1.828, 1.536),
    (-7.72, 0.109, None),
    (-7.722, 1.135, 1.619),
    (3.71, 1.0, None),  # 10
    (-15.694, 0.4, 1.546),
    (-18.253, 0.1, None),
    (79.941, 1.104, 1.667),
    (-4.271, 0.523, None),
    (-11.824, 0.7, 1.644),  # 15
    (10.518, 4.3, None),
    (0.0, 0.11, 1.518),
    (0.0, 1.665, None),  # 18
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
