"""Miniature camera lens, 7 elements, 4.12 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.1147, 0.001242, 0.002157, -0.00108, 0.001756, -0.0008, 0.000253, -8.8e-05, 0.0, 0.0),
    3: (-28.8011, -0.03973, 0.13593, -0.20751, 0.20462, -0.12793, 0.045642, -0.00702, 0.0, 0.0),
    4: (8.4478, -0.15004, 0.31038, -0.46394, 0.52703, -0.44236, 0.27487, -0.12337, 0.03756, -0.00602),
    5: (1.4262, -0.13126, 0.21452, -0.23885, 0.1355, 0.085715, -0.16314, 0.076924, 0.0, 0.0),
    6: (-94.8371, -0.078233, 0.018429, -0.05739, -0.17716, 1.0145, -2.1301, 2.3739, -1.3682, 0.32388),
    7: (-42.7914, -0.10017, -0.13683, 0.62009, -2.134, 4.5115, -5.9198, 4.7579, -2.144, 0.41301),
    8: (21.7658, -0.11643, -0.064557, 0.29219, -1.1494, 2.7362, -3.9637, 3.5242, -1.7712, 0.38395),
    9: (31.1394, -0.075609, -0.033648, 0.11295, -0.27965, 0.43645, -0.41519, 0.23938, -0.07839, 0.011405),
    10: (-36.3041, -0.0028649, -0.017954, 0.014708, -0.02704, 0.017152, -0.0025, -0.00181, 0.000813, -9.4e-05),
    11: (-1.1812, 0.081185, -0.083114, 0.10975, -0.13179, 0.098856, -0.04613, 0.013455, -0.00225, 0.000163),
    12: (99.0, -0.061204, 0.024709, -0.02254, 0.000398, 0.005999, -0.00284, 0.000641, -7.5e-05, 3.59e-06),
    13: (10.0411, -0.11352, 0.081313, -0.07096, 0.043414, -0.01846, 0.005423, -0.00104, 0.000114, -5.5e-06),
    14: (-2.4486, -0.056809, 0.033802, -0.01025, 0.004003, -0.0015, 0.000358, -4.9e-05, 3.54e-06, -1.1e-07),
    15: (-29.7935, -0.042986, 0.021429, -0.00749, 0.001871, -0.00036, 5.04e-05, -4.8e-06, 2.82e-07, -7.5e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.5924, None),  # 1
    (1.7376, 0.726, 1.55),
    (22.8651, 0.0881, None),
    (5.5508, 0.217, 1.65),
    (2.3237, 0.3878, None),  # 5
    (14.021, 0.3216, 1.55),
    (-12.2305, 0.1844, None),
    (-5.5068, 0.3732, 1.65),
    (-8.3427, 0.4589, None),
    (-13.8047, 0.662, 1.55),  # 10
    (-1.5891, 0.025, None),
    (-74.1945, 0.4078, 1.65),
    (14.6551, 0.4646, None),
    (-2.0716, 0.2, 1.55),
    (4.2333, 0.1417, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.4042, None),  # 17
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
