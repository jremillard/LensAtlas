"""Miniature camera lens, 5 elements, 2.77 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2543, -0.04666, -0.4372, 1.882, -2.935, -10.91, 31.48, -25.01, 9.604, 2.944),
    3: (5.892, 0.04011, -0.2151, 3.239, -11.71, 3.209, 54.92, 0.0, 13.66, -30.19),
    4: (-121.3, -0.652, 0.642, -5.189, 3.2, 14.15, -8.26, -111.0, -78.29, -239.5),
    5: (-100000000000.0, 0.08052, -0.1043, 0.04587, 0.002467, -0.00727, -0.001161, 0.001061, 0.0001707, -8.488e-05),
    6: (-1.27, 0.1413, -0.02039, -0.002146, 0.0001936, 0.0003325, -4.6e-05, 0.0, 0.0, 0.0),
    9: (-10000000.0, 0.2237, -0.3293, 0.1519, -0.01753, -0.004949, 0.0005386, 0.0002683, 2.957e-05, -1.897e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.868, 0.35, 1.487),  # 1
    (0.0, 0.444, 1.589),
    (5.0, 0.387, None),
    (-4.066, 1.249, 1.589),
    (-194.882, 0.16, None),  # 5
    (-2.159, 0.05, 1.574),
    (0.0, 0.3, 1.514),
    (0.0, 0.18, 1.574),
    (6.243, 0.058, None),  # 9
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
