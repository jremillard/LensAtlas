"""Miniature camera lens, 6 elements, 4.02 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.877125, 0.012836, 0.0146034, -0.0525766, 0.0613042, -0.043266, -0.00265743, 0.0),
    2: (-1.0, -0.0134306, 0.0342553, -0.0363518, -0.0871745, 0.119766, -0.0498156, 0.0),
    4: (-9.94625, -0.0421808, 0.189653, -0.225042, 0.146391, -0.105664, 0.0844373, 0.0),
    5: (-1.0, -0.0648514, 0.132163, -0.0931531, 0.00297241, 0.0310189, -0.000502237, 0.0),
    6: (-1.11514, -0.249968, 0.136002, -0.242581, 0.112859, -0.0252004, 0.000249946, 0.0),
    7: (-1.0, -0.200438, 0.209963, -0.124098, 0.0712914, -0.0186069, -0.00464107, 0.0),
    8: (-1.0, -0.0855085, 0.100109, 0.0111046, -0.0223439, 0.00559714, -0.00204299, 0.0),
    9: (-2.30166, -0.00884323, -0.0230422, -0.00912149, 0.00117756, 0.00203021, 0.0, 0.0),
    10: (0.640726, -0.00994433, 0.00512169, 0.00171985, 4.70577e-05, -1.83282e-05, 0.0, 0.0),
    11: (-0.764281, 0.108376, -0.0420513, 0.0338354, -0.0108665, 0.00130832, 2.31801e-05, 0.0),
    12: (-2.17333, 0.0954478, -0.0419814, 0.00784309, -0.000622936, 5.68403e-05, -3.56301e-06, -3.61882e-07),
    13: (-1.0, 0.040617, -0.0165135, 0.00205698, 2.00931e-05, -1.7104e-05, -1.2661e-06, 2.79655e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.89624, 0.586, 1.544),  # 1
    (-8.7812, -0.008, None),
    (0.0, 0.178, None),
    (-5.5276, 0.264, 1.614),
    (4.8571, 0.434, None),  # 5
    (53.6143, 0.277, 1.583),
    (-4.1565, 0.213, None),
    (-1.85353, 0.758, 1.544),
    (-1.56788, 0.15, None),
    (-2.75316, 0.937, 1.544),  # 10
    (-0.98453, 0.4, None),
    (-0.997, 0.562, 1.607),
    (-23.8095, 0.4, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.287, None),  # 15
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
