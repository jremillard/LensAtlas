"""Miniature camera lens, 7 elements, 3.95 mm, f/1.581. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-7.5279, 0.0857, -0.105, 0.0528, -0.0256, -0.0221, 0.0379, -0.0166, 0.0023, 0.0),
    2: (-19.893, -0.0142, -0.1337, 0.0682, 0.0621, -0.0783, 0.0306, -0.0031, -0.0006, 0.0),
    3: (-0.0142, -0.0449, -0.0418, -0.0147, 0.1136, 0.012, -0.1333, 0.0892, -0.0193, 0.0),
    4: (0.0, 0.0281, -0.189, 0.276, -0.0808, -0.2297, 0.2908, -0.1382, 0.024, 0.0),
    5: (-6.2325, -0.0763, -0.0054, -0.0795, 0.6054, -1.1875, 1.107, -0.5047, 0.0912, 0.0),
    6: (0.4782, -0.115, 0.1396, -0.2676, 0.5637, -0.7991, 0.6898, -0.325, 0.0682, 0.0),
    7: (0.0, -0.0188, -0.0772, 0.0717, 0.0184, -0.081, 0.0225, 0.0277, -0.0139, 0.0),
    8: (0.0, -0.0127, -0.1356, 0.0837, 0.0781, -0.1502, 0.0847, -0.0163, 0.0, 0.0),
    9: (-49.08, 0.1815, -0.3205, 0.2837, -0.2161, 0.1317, -0.0595, 0.0158, -0.0017, 0.0),
    10: (-5.4303, -0.0205, 0.025, -0.1003, 0.1046, -0.0624, 0.0222, -0.0043, 0.0003, 0.0),
    11: (-1.136, 0.0314, -0.2615, 0.3261, -0.2695, 0.133, -0.0369, 0.0053, -0.0003, 0.0),
    12: (0.0272, -0.1293, 0.0241, 5e-05, -0.0123, 0.0085, -0.0024, 0.0003, -2e-05, 0.0),
    13: (-0.8, -0.5247, 0.2994, -0.1227, 0.0414, -0.0108, 0.002, -0.0002, 2e-05, -4e-07),
    14: (-1.3207, -0.3666, 0.2425, -0.1248, 0.0468, -0.0121, 0.002, -0.0002, 1e-05, -3e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9512, 0.4488, 1.546),  # 1
    (3.1152, 0.126, None),
    (2.8686, 0.5753, 1.546),
    (-12.9825, 0.0186, None),
    (4.5064, 0.1856, 1.679),  # 5
    (2.1969, 0.5197, None),
    (-2108.8653, 0.2796, 1.679),
    (-6755.4364, 0.1715, None),
    (3.1135, 0.2734, 1.546),
    (3.2672, 0.2417, None),  # 10
    (3.2228, 0.365, 1.679),
    (2.5388, 0.1438, None),
    (1.4451, 0.5122, 1.537),
    (1.268, 0.2501, None),
    (0.0, 0.11, 1.519),  # 15
    (0.0, 0.5924, None),  # 16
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
