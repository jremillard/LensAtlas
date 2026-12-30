"""Miniature camera lens, 6 elements, 4.73 mm, f/1.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-11.0337, 0.080647, -0.06286, 0.037813, -0.01671, 0.0037472, -0.00030845, 0.0, 0.0, 0.0),
    3: (-10.0974, -0.02537, -0.01229, -8.8443e-05, 0.004851, -0.0019732, 0.0002875, 0.0, 0.0, 0.0),
    4: (-24.1958, 0.003362, -0.033, 0.006632, 0.009794, -0.004816, 0.00062339, 0.0, 0.0, 0.0),
    5: (-68.0044, 0.023566, -0.0923, 0.076472, -0.03381, 0.0076956, -0.00071581, 0.0, 0.0, 0.0),
    6: (-60.0921, 0.01984, -0.06996, 0.050024, -0.02193, 0.0065258, -0.00080972, 0.0, 0.0, 0.0),
    7: (-6.292, -0.00459, 0.011107, -0.025961, 0.021106, -0.007388, 0.0012471, 0.0, 0.0, 0.0),
    8: (-27.2177, -0.03352, 0.019847, -0.024186, 0.019524, -0.011149, 0.0034337, -0.0004, 0.0, 0.0),
    9: (8.0, -0.07761, 0.030816, -0.015553, 0.007069, -0.002493, 0.00052021, -4e-05, 0.0, 0.0),
    10: (0.0, -0.09005, 0.003804, 0.01495, -0.04767, 0.046048, -0.02365, 0.006683, -0.00096, 5.4802e-05),
    11: (0.0, -0.08213, 0.10099, -0.11885, 0.076254, -0.030789, 0.007937, -0.00125, 0.000109, -3.9776e-06),
    12: (-0.6531, -0.39885, 0.20695, -0.09423, 0.037231, -0.010412, 0.001868, -0.0002, 1.23e-05, -3.1715e-07),
    13: (-3.7621, -0.18273, 0.10102, -0.04186, 0.012003, -0.0022094, 0.000249, -1.6e-05, 5.15e-07, -5.3624e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4184, None),  # 1
    (2.4375, 0.7092, 1.57),
    (3.8713, 0.2103, None),
    (4.002, 0.6365, 1.54),
    (-22.2421, 0.033, None),  # 5
    (8.1544, 0.253, 1.67),
    (3.4149, 0.553, None),
    (-48.7489, 0.6963, 1.73),
    (-52.9433, 0.3369, None),
    (2.3729, 0.5665, 1.54),  # 10
    (3.5264, 0.4163, None),
    (2.0783, 0.5485, 1.54),
    (1.3744, 0.4035, None),
    (0.0, 0.121, 1.52),
    (0.0, 0.621, None),  # 15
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
