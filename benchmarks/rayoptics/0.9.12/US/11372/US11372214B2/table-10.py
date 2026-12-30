"""Miniature camera lens, 6 elements, 1.845 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.092  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.301, 0.214, -0.1286, 0.06466, -0.02243, 0.00497, -0.0006247, 3.347e-05),
    2: (-16.86, 0.2415, 0.1509, -0.8609, 1.726, -1.805, 1.001, -0.2287),
    3: (2.74, -0.03077, -0.2751, 1.259, -3.478, 5.736, -5.086, 1.868),
    4: (-13.89, 0.008448, -0.3457, 1.477, -3.996, 7.541, -8.726, 4.64),
    6: (13.78, 0.105, -0.4094, 0.2333, 4.543, -25.05, 53.0, -43.4),
    7: (0.4132, -0.3227, 0.4614, -0.7123, 0.7565, -1.274, 1.689, -1.355),
    8: (-6.228, -0.4867, 0.332, -0.7953, 2.374, -4.076, 3.775, -1.6),
    9: (-10.14, -0.04893, -0.3098, 0.8903, -1.197, 0.9227, -0.386, 0.06389),
    10: (-27.93, 0.08592, -0.1988, 0.5746, -0.7795, 0.5409, -0.1825, 0.02205),
    11: (-2.286, 0.0098, -0.08161, -0.07457, 0.2495, -0.1739, 0.05489, -0.007375),
    12: (-16.92, -0.1458, -0.05011, 0.06576, -0.02364, 0.004937, -0.000629, 3.43e-05),
    13: (-4.359, -0.166, 0.08773, -0.03857, 0.01157, -0.002062, 0.0001777, -4.178e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.2806, 0.576, 1.5439),  # 1
    (-6.7272, 0.622, None),
    (-4.72982, 0.388, 1.615),
    (-2.9873, 0.078, None),
    (0.0, -0.02, None),  # 5
    (5.20615, 0.671, 1.5267),
    (-2.15712, 0.152, None),
    (2.50552, 0.24, 1.6613),
    (1.91683, 0.215, None),
    (-3.48279, 0.868, 1.5439),  # 10
    (-0.79184, 0.05, None),
    (1.32596, 0.33, 1.6447),
    (0.60481, 0.4, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.619, None),  # 15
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
