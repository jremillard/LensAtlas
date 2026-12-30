"""Miniature camera lens, 4 elements, 4.927 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    2: (-0.76606846, 0.00322825, 0.01501827, 0.03846796, -0.08440746, 0.08352447, -0.0221805, 0.02810002, -0.05040044, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (98.0, -0.005398933, 0.0791822, -0.0794468, 0.005074747, 0.07568037, -0.1176186, -0.03362237, 0.06312976, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (48.411473, 0.009926913, 0.04593369, -0.03243205, 0.07152448, -0.105904, -0.07873908, 0.09297672, 0.01451813, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (14.522076, 0.03441497, -0.06802114, 0.1578323, -0.1071641, -0.03107251, 0.02648933, 0.02791601, -0.00128071, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (6.7745258, -0.0009207931, -0.04625123, 0.01865629, -0.00940219, -0.03791022, 0.01024712, 0.03764729, -0.03210327, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-8.0327087, -0.1630446, -0.00399799, 0.05101168, -0.01151163, -0.008962309, -0.001306362, 0.003146917, 0.0002743939, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-51.0, -0.2084604, 0.06467303, -0.007710277, 0.006822721, 0.006792553, -0.003168994, -0.001080769, 0.0003531437, 1.328321e-05, 1.126175e-05, 5.817886e-06, 1.619563e-06, -5.963095e-07, -4.990195e-07),
    9: (-8.3761813, -0.08809985, 0.03092335, -0.03520502, 0.03034503, -0.01206956, 0.0006440246, 0.0007712796, -0.0001613552, 1.172131e-06, 6.250969e-07, -1.743494e-07, -7.560925e-08, 4.162646e-08, 4.081912e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.2, None),  # 1
    (1.519, 0.687, 1.51),
    (-10.244, 0.102, None),
    (-11.741, 0.417, 1.614),
    (3.987, 0.879, None),  # 5
    (-3.23, 1.157, 1.534),
    (-1.619, 0.225, None),
    (100.0, 0.625, 1.534),
    (1.744, 0.547, None),
    (0.0, 0.3, 1.516),  # 10
    (0.0, 0.445, None),  # 11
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
