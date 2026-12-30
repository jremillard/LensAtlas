"""Miniature camera lens, 5 elements, 3.98 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.3922, -0.010332, 0.2039, -1.0644, 3.2667, -6.2049, 7.3235, -5.2554, 2.083, -0.3483),
    2: (-90.1268, -0.20111, -0.64361, 5.8215, -18.436, 33.392, -37.639, 26.12, -10.221, 1.725),
    3: (-48.6402, -0.27786, -0.089037, 4.837, -18.361, 37.555, -47.172, 36.375, -15.77, 2.9395),
    4: (10.9117, -0.033076, 0.04575, 0.60714, 0.16881, -10.903, 36.217, -54.427, 40.193, -11.727),
    5: (-99.0, -0.21778, 0.38704, -1.0502, -0.70188, 12.731, -37.769, 54.733, -40.424, 12.203),
    6: (99.0, -0.17043, 0.083952, -0.32693, 0.93641, -1.9251, 2.4933, -1.9413, 0.83431, -0.14939),
    7: (99.0, -0.1317, 0.21472, -0.52702, 0.60964, -0.36815, 0.041541, 0.081902, -0.042982, 0.0064761),
    8: (-1.318, 0.032475, -0.090158, 0.27947, -0.49636, 0.47953, -0.25881, 0.078809, -0.012714, 0.00084692),
    9: (-3.7632, -0.03224, -0.055232, 0.083509, -0.041658, 0.010838, -0.0015624, 0.00011085, -1.5586e-06, -1.5803e-07),
    10: (-99.0, 0.064471, -0.10747, 0.075997, -0.033902, 0.0098772, -0.0018949, 0.00023223, -1.6484e-05, 5.152e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4335, 0.7452, 1.55),  # 1
    (3.3879, 0.0231, None),
    (3.7257, 0.246, 1.67),
    (3.2335, 0.4609, None),
    (-13.0589, 0.3994, 1.55),  # 5
    (-92.9796, 0.3001, None),
    (0.0, 0.543, 1.55),
    (-1.462, 0.4664, None),
    (-0.8658, 0.4, 1.54),
    (-3.2459, 0.3618, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.3432, None),  # 12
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
