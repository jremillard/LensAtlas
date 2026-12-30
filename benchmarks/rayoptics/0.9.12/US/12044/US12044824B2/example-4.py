"""Camera lens, 4 elements, 12.6 mm, f/3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.64  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.0856, -0.00064559, -0.00025217, -7.8863e-06, -2.2301e-06, 3.5666e-08, 0.0, 0.0),
    2: (199.84, -0.0090343, 0.0028475, -0.00062927, 5.9922e-05, -3.579e-06, 0.0, 0.0),
    4: (93.141, -0.002613, 0.0033291, -0.00075582, 3.8116e-05, 0.0, 0.0, 0.0),
    5: (-24.096, 0.011847, 0.004138, -0.00098853, 0.00026641, -3.5522e-05, -4.4392e-06, 0.0),
    6: (-190.37, -0.019507, 0.0047807, -0.0018983, 9.2454e-05, 4.3546e-06, 3.2086e-06, -5.104e-06),
    7: (-3.9821, -0.015152, 0.00954, -0.0054469, 0.0014096, -0.0001921, 7.3593e-06, 1.6056e-06),
    8: (-134.65, -0.0028367, 0.0060277, -0.0030027, 0.00070886, -8.5577e-05, 7.2358e-06, -9.2174e-09),
    9: (200.0, 9.0766e-05, 0.00037026, -1.4445e-05, -6.4115e-06, 1.6545e-05, -4.4125e-06, 4.8053e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.838, 2.385, 1.54),  # 1
    (-48.196, 0.079, None),
    (0.0, 0.176, None),
    (19.062, 2.457, 1.66),
    (7.928, 0.686, None),  # 5
    (69.251, 1.429, 1.54),
    (5.649, 0.204, None),
    (43.075, 1.317, 1.66),
    (-33.004, 0.535, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 3.557, None),  # 11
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
