"""Miniature camera lens, 4 elements, 3.35 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.355077, 0.00536775, -0.136818, 0.387983, -0.850583, 0.0, 0.0, 0.0),
    2: (2.93499, 0.189899, -0.407722, -0.529106, 0.956898, 0.0, 0.0, 0.0),
    4: (23547.3, 0.381627, -0.601381, 0.182084, 0.649611, 0.0, 0.0, 0.0),
    5: (2.71606, 0.254776, -0.179844, 0.498212, 0.0, 0.0, 0.0, 0.0),
    6: (0.257153, -0.0617848, -0.594131, 0.579064, 0.546547, 0.0377591, -3.52552, 4.87822),
    7: (-0.861389, 0.0807578, -0.206229, 0.0353647, -0.02223, 0.149888, 0.119465, -0.157199),
    8: (-11525.0, -0.171285, 0.10519, -0.0130834, -0.00781108, 0.000552897, 0.000938723, -0.000229925),
    9: (-9.76748, -0.149222, 0.0831522, -0.0371461, 0.00673686, 0.000822561, -0.00049354, 4.68785e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.21635, 0.49, 1.544),  # 1
    (-6.0424, 0.005, None),
    (0.0, 0.049, None),
    (-90.0837, 0.27, 1.632),
    (2.00415, 0.613, None),  # 5
    (-1.28956, 0.603, 1.53),
    (-0.79929, 0.095, None),
    (-100.0, 0.635, 1.53),
    (1.56482, 0.43, None),
    (0.0, 0.3, 1.517),  # 10
    (0.0, 0.493, None),  # 11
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
