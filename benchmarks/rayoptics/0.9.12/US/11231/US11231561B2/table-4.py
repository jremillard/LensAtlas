"""Wide-angle lens, 8 elements, 1.601 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.08  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -0.003222183, 9.48562e-05, -1.143585e-06, -7.335783e-09, 0.0, 0.0),
    4: (-0.57659984, 0.001859319, -0.001000232, 1.643372e-05, 0.0, 0.0, 0.0),
    5: (0.0, 0.004747473, -0.0003395912, 0.0001442903, 0.0, 0.0, 0.0),
    6: (0.0, 0.008022545, -0.002035585, 0.0009170244, -0.0001001551, 0.0, 0.0),
    9: (0.0, -0.008321899, -0.001895069, -2.310353e-05, 0.0, 0.0, 0.0),
    10: (-0.002225356, 0.004805045, -0.0002964869, 6.256485e-05, 0.0, 0.0, 0.0),
    11: (0.0, 0.002984886, 0.0001962828, 0.0, 0.0, 0.0, 0.0),
    12: (-0.2749379, 0.005901228, -0.0002425862, -0.0002972174, 0.0, 0.0, 0.0),
    13: (-0.2749379, 0.008901228, -0.0002425862, -0.0002972174, 0.0, 0.0, 0.0),
    14: (0.0, 0.02351106, -0.004446172, 0.0006401527, -2.920476e-05, 0.0, 0.0),
    15: (0.0, 0.01150292, -0.002314576, 5.7925e-05, 0.0, 0.0, 0.0),
    16: (0.0, -0.01344924, 0.003982074, -0.000968254, 9.633928e-05, -3.294368e-06, 1.569481e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.046, 1.0, 1.804),  # 1
    (4.361, 2.631, None),
    (15.759, 1.3, 1.545),
    (1.854, 1.727, None),
    (43.262, 2.586, 1.661),  # 5
    (-5.47, 0.48, None),
    (0.0, 0.03, None),
    (0.0, 0.501, None),
    (-24.265, 1.819, 1.553),
    (-2.522, 0.155, None),  # 10
    (40.846, 1.539, 1.661),
    (2.178, 0.02, 1.502),
    (2.178, 2.951, 1.545),
    (-3.95, 0.1, None),
    (-11.43, 0.705, 1.545),  # 15
    (-67.293, 0.1, None),
    (0.0, 0.7, 1.517),
    (0.0, 1.655, None),  # 18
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
