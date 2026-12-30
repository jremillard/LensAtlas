"""Miniature camera lens, 4 elements, 1.4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.07  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0337, -0.025603, 0.03108, -0.23901, 0.88799, -2.0166, 2.7517, -2.2038, 0.94326, -0.16614),
    2: (-5.2058, -1.094, 6.8572, -23.252, 49.988, -69.946, 63.066, -35.193, 11.029, -1.4815),
    3: (10.4476, -1.1273, 6.8492, -21.137, 38.569, -37.996, 10.736, 14.854, -14.65, 3.9433),
    4: (79.2166, -0.20858, 0.92688, -0.32332, -7.4887, 25.221, -33.656, 11.301, 15.19, -11.418),
    6: (-99.0, 0.43809, -1.8496, 6.9877, -19.805, 38.735, -50.19, 40.665, -18.522, 3.599),
    7: (-97.5021, 0.02854, 0.065985, -0.5508, 1.803, -3.9941, 5.5409, -4.7061, 2.2369, -0.44939),
    8: (-33.1741, -1.0598, 1.27, -3.6803, 14.476, -39.187, 63.369, -59.62, 29.935, -6.1464),
    9: (-5.4585, -0.68035, 0.85177, -0.65423, 0.011324, 0.52873, -0.5513, 0.27641, -0.072276, 0.0081061),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.353, 1.0208, 1.546),  # 1
    (-2.4091, 0.03, None),
    (-3.8514, 0.2385, 1.678),
    (7.8264, 0.0639, None),
    (0.0, 1.0669, None),  # 5
    (2.9507, 0.6382, 1.678),
    (6.4371, 1.4937, None),
    (2.0811, 0.2454, 1.536),
    (0.7897, 0.6152, None),
    (0.0, 0.21, 1.517),  # 10
    (0.0, 0.7775, None),  # 11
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
