"""Wide-angle lens, 6 elements, 3.179 mm, f/2.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (2.5698, -0.041108, -0.034107, 0.044438, -0.069935, 0.095203, -0.075272, 0.030301, -0.0048431, -0.0001012),
    2: (0.6754, 0.012054, -0.15108, 0.78724, -2.9058, 6.8987, -10.158, 9.0752, -4.5167, 0.95979),
    3: (-21.6225, 0.011804, -0.039168, -0.58792, 2.9446, -7.8459, 12.888, -12.955, 7.3602, -1.8166),
    4: (2.9514, 0.16652, -1.6263, 9.8493, -41.636, 119.74, -226.64, 269.29, -181.34, 52.676),
    6: (-5.9445, 0.20542, -1.7908, 11.06, -47.821, 140.81, -275.16, 340.18, -240.08, 73.547),
    7: (1.8418, -0.157, 0.95938, -3.6528, 9.5336, -17.475, 22.568, -19.161, 9.3921, -1.9678),
    8: (-94.8154, -0.31423, 1.2513, -4.2705, 10.34, -17.867, 21.971, -18.0, 8.6533, -1.8304),
    9: (-2.0058, -0.13682, 0.44699, -0.90127, 1.3718, -1.622, 1.5601, -1.1219, 0.49868, -0.09881),
    10: (-39.7783, -0.085715, 0.044397, -0.13147, 0.31429, -0.36523, 0.33441, -0.24323, 0.1074, -0.020291),
    11: (-1.4683, -0.038811, 0.016079, -0.30824, 0.99777, -1.6307, 1.5644, -0.85051, 0.24111, -0.027765),
    12: (0.9137, -0.2468, 0.17334, -0.016064, -0.042035, 0.045077, -0.025473, 0.0082071, -0.0014052, 9.967e-05),
    13: (-8.1908, -0.18621, 0.16405, -0.10958, 0.052904, -0.017954, 0.0041224, -0.00060651, 5.1472e-05, -1.9138e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.5994, 0.27, 1.546),  # 1
    (1.9395, 0.4876, None),
    (-4.0625, 0.3726, 1.645),
    (-4.1668, 0.0509, None),
    (0.0, -0.0232, None),  # 5
    (1.9504, 0.819, 1.546),
    (-1.9063, 0.05, None),
    (2000.0, 0.28, 1.645),
    (2.2585, 0.4015, None),
    (-13.4186, 0.6745, 1.536),  # 10
    (-1.4168, 0.5001, None),
    (-2.6323, 0.3839, 1.536),
    (1.866, 0.321, None),
    (0.0, 0.212, 1.517),
    (0.0, 0.4, None),  # 15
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
