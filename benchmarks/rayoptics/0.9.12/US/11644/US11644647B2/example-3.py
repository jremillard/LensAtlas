"""Miniature camera lens, 7 elements, 4.255 mm, f/1.573. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-7.5196, 0.0675, -0.0698, 0.0244, -0.0005, -0.0217, 0.0206, -0.0071, 0.0008, 0.0),
    2: (-19.661, -0.0151, -0.0861, 0.0413, 0.0298, -0.039, 0.0177, -0.0036, 0.0002, 0.0),
    3: (0.042, -0.0353, -0.035, 0.0213, 0.0118, 0.039, -0.0637, 0.0319, -0.0057, 0.0),
    4: (0.0, 0.0138, -0.0906, 0.077, 0.0651, -0.1861, 0.1549, -0.0588, 0.0085, 0.0),
    5: (-5.6502, -0.0674, 0.0271, -0.09, 0.3133, -0.4772, 0.3722, -0.1445, 0.0223, 0.0),
    6: (0.5327, -0.095, 0.1043, -0.1591, 0.2628, -0.3071, 0.2264, -0.0923, 0.017, 0.0),
    7: (0.0, -0.0225, -0.0148, -0.069, 0.2153, -0.2647, 0.159, -0.0441, 0.0038, 0.0),
    8: (0.0, -0.014, -0.0765, 0.0175, 0.0813, -0.0977, 0.0453, -0.0076, 0.0, 0.0),
    9: (-44.395, 0.1485, -0.2238, 0.1807, -0.1245, 0.0673, -0.0262, 0.0059, -0.0005, 0.0),
    10: (-4.0715, -0.0248, 0.0377, -0.0832, 0.0717, -0.036, 0.0107, -0.0017, 0.0001, 0.0),
    11: (-1.1211, 0.0048, -0.1328, 0.1439, -0.1087, 0.0484, -0.0119, 0.0015, -8e-05, 0.0),
    12: (0.0464, -0.1304, 0.0607, -0.038, 0.0125, -0.0018, 4e-05, 2e-05, -2e-06, 0.0),
    13: (-0.795, -0.4234, 0.1968, -0.0585, 0.0131, -0.0023, 0.0003, -3e-05, 2e-06, -4e-08),
    14: (-1.3233, -0.2821, 0.1513, -0.0644, 0.0208, -0.0048, 0.0007, -7e-05, 4e-06, -8e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.1102, 0.4834, 1.546),  # 1
    (3.4162, 0.135, None),
    (3.0558, 0.6301, 1.546),
    (-15.1552, 0.02, None),
    (4.578, 0.2, 1.679),  # 5
    (2.2551, 0.5241, None),
    (-1287.3355, 0.303, 1.679),
    (-1287.3355, 0.1843, None),
    (3.2433, 0.2905, 1.546),
    (3.4026, 0.2823, None),  # 10
    (3.428, 0.3922, 1.679),
    (2.7145, 0.1579, None),
    (1.5516, 0.5459, 1.537),
    (1.3918, 0.2466, None),
    (0.0, 0.11, 1.519),  # 15
    (0.0, 0.679, None),  # 16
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
