"""Miniature camera lens, 6 elements, 3.94 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0324, -0.00079682, -0.0049632, 0.058681, -0.22104, 0.44967, -0.55464, 0.40796, -0.16531, 0.028067),
    2: (-99.0, -0.1028, 0.39937, -0.89686, 1.3334, -1.2484, 0.55786, 0.085541, -0.19999, 0.061218),
    4: (-5.7776, -0.17524, 0.54991, -0.81367, -0.047077, 3.4596, -8.2326, 9.7238, -5.9727, 1.5233),
    5: (-1.4836, -0.089309, 0.25518, 0.059413, -2.3418, 8.9686, -18.849, 24.151, -17.818, 5.8995),
    6: (-89.8524, -0.096488, -0.033644, 0.577, -5.2433, 22.608, -56.41, 81.941, -64.56, 21.408),
    7: (-99.0, -0.10716, -0.20821, 1.3791, -5.5279, 12.977, -19.193, 17.595, -9.1288, 2.0553),
    8: (-1.8557, -0.22461, 0.105, -0.34855, 1.3848, -3.456, 4.7521, -3.51, 1.3151, -0.19991),
    9: (10.571, -0.2178, 0.13634, -0.33216, 0.94166, -1.6145, 1.6248, -0.9274, 0.27756, -0.03389),
    10: (99.0, -0.0634, 0.0094292, -0.27775, 0.77644, -1.0527, 0.82778, -0.38948, 0.10139, -0.011125),
    11: (-7.0143, -0.14931, 0.24322, -0.45315, 0.57216, -0.41812, 0.18003, -0.045491, 0.006266, -0.00036425),
    12: (-2.7636, -0.19266, 0.063259, 0.040951, -0.035229, 0.011734, -0.0021881, 0.0002396, -1.4417e-05, 3.677e-07),
    13: (-10.509, -0.16418, 0.12517, -0.072438, 0.029352, -0.0082509, 0.0015562, -0.00018708, 1.297e-05, -3.9457e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5558, 0.7783, 1.55),  # 1
    (12.0405, 0.1392, None),
    (0.0, -0.0864, None),
    (4.9134, 0.2, 1.67),
    (2.3807, 0.2771, None),  # 5
    (17.5554, 0.3944, 1.55),
    (-82.6083, 0.2156, None),
    (-11.7142, 0.3, 1.67),
    (-35.461, 0.2649, None),
    (187.1627, 0.6772, 1.55),  # 10
    (-1.1718, 0.2106, None),
    (-3.2748, 0.3152, 1.54),
    (1.3474, 0.2615, None),
    (0.0, 0.1101, 1.52),
    (0.0, 0.6324, None),  # 15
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
