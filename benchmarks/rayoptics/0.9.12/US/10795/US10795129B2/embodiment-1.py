"""Miniature camera lens, 6 elements, 3.658 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.25618, -0.024463582, -0.012113077, -0.01382165, 0.028824189, 0.001008139, -0.00596807, -0.010669828),
    2: (4.1536, -0.016683908, -0.061788235, 0.043726139, 0.015419404, -0.024677149, -0.031517986, 0.008252208),
    3: (6.9106, 0.007475638, -0.05592609, -0.040387669, 0.023728416, -0.00803286, 0.012702066, -0.060650289),
    4: (-2477.5, -0.066332699, 0.022184891, -0.13147734, 0.059121367, 0.009327317, -0.013670044, 0.000289212),
    5: (-8.9814, -0.14918421, 0.030775291, -0.025846974, -0.032660161, 0.083888904, -0.033546092, 0.000991251),
    6: (-10.201, -0.019175583, 0.037029211, -0.13472883, 0.2025775, -0.12308846, 0.033383545, -0.004228633),
    7: (-36.93, 0.006258521, -0.014352349, 0.066759423, -0.055943038, -0.002537173, 0.024924091, -0.008975845),
    8: (771.63, -0.019076046, -0.080695111, 0.12566034, -0.096729523, 0.042896648, -0.006443359, -0.000266053),
    9: (-77.906, 0.14256517, -0.29476588, 0.3941406, -0.438343, 0.3051403, -0.11610185, 0.017823306),
    10: (-4.7495, -0.094050722, 0.21127236, -0.26280552, 0.17431266, -0.065246257, 0.0127, -0.000978),
    11: (-11.955, -0.094050722, 0.030879278, -0.003189707, 4.93537e-05, 4.21e-05, 1.51e-06, -9.82e-07),
    12: (-5.954, -0.13772764, 0.015923648, -0.002682862, 0.000183405, 2.8e-06, -6.43e-07, -3.27e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.476, 0.241, 1.5732),  # 1
    (3.329, 0.051, None),
    (3.08, 0.64, 1.5619),
    (26.779, 0.062, None),
    (3.752, 0.23, 1.6638),  # 5
    (2.393, 0.183, None),
    (5.76, 0.533, 1.5431),
    (-38.893, 0.479, None),
    (-3.866, 0.453, 1.7119),
    (-6.323, 0.083, None),  # 10
    (1.628, 0.966, 1.7478),
    (1.371, 0.462, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.456, None),  # 14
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
