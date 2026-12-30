"""Projection lens, 13 elements, focal length 1, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.0, -0.008307, 0.01372, -0.001951, -0.0003768, 0.000129, -7.302e-06, -1.144e-06, 1.08e-07, 8.532e-09, -1.044e-09, -8.385e-12, 1.154e-12, 2.195e-13, 2.674e-14, -1.359e-15, -6.387e-16, -6.797e-17, 1.136e-17),
    2: (-3.798, -0.01034, 0.01431, -0.00243, -3.022e-05, 1.611e-05, -1.134e-06, 1.657e-06, -1.002e-07, -5.531e-08, 6.039e-09, 7.933e-12, 2.907e-12, 5.258e-14, -8.524e-14, -1.304e-14, -2.302e-15, 2.496e-16, 6.851e-18),
    15: (0.0, 0.0, 0.0168, 0.0, -0.0009675, 0.0, 4.256e-05, 0.0, 5.471e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 0.0, 0.01594, 0.0, -0.0007266, 0.0, 7.16e-06, 0.0, 7.384e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-7.287, 1.173, 1.491),  # 1
    (-12.924, 0.734, None),
    (12.861, 0.421, 1.84666),
    (5.199, 3.657, None),
    (-27.476, 0.261, 1.713),  # 5
    (3.085, 2.817, 1.6398),
    (-3.855, 1.341, 1.804),
    (10.984, 13.033, None),
    (0.0, 2.857, None),
    (4.669, 0.778, 1.84666),  # 10
    (16.985, 1.312, None),
    (-21.473, 0.209, 1.804),
    (3.074, 1.567, 1.497),
    (-6.264, 0.05, None),
    (-4.865, 0.419, 1.491),  # 15
    (-9.129, 0.05, None),
    (7.528, 1.505, 1.48749),
    (-3.035, 0.221, 1.834),
    (5.517, 1.347, 1.497),
    (-6.913, 0.067, None),  # 20
    (13.121, 1.641, 1.497),
    (-4.527, 3.853, None),
    (0.0, 6.393, 1.51633),
    (0.0, -0.0009906175, None),  # 24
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
