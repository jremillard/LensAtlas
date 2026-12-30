"""Miniature camera lens, 6 elements, 3.748 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.74378, -0.028744251, -0.007976134, -0.017581216, 0.024299338, -0.000739365, -0.00411051, -0.005768169),
    2: (3.9076, -0.016671456, -0.078627621, 0.045030835, 0.018253863, -0.023301655, -0.031200287, 0.008658203),
    3: (6.9769, 0.002566621, -0.040599884, -0.04553605, 0.022337696, -0.003426476, 0.018687705, -0.056105008),
    4: (-1603.3, -0.064952264, 0.032600386, -0.13122779, 0.057455737, 0.009164052, -0.013216769, 0.000914682),
    5: (-6.5161, -0.15035834, 0.027241343, -0.026088369, -0.032328458, 0.084433467, -0.033306159, 0.000986861),
    6: (-10.146, -0.01066902, 0.041460475, -0.13299447, 0.20247601, -0.12319024, 0.033399735, -0.004198102),
    7: (-35.501, 0.006308779, -0.01480532, 0.066328821, -0.05580043, -0.002300658, 0.024894676, -0.009080976),
    8: (769.39, -0.018824814, -0.079914251, 0.12599476, -0.096652075, 0.042863519, -0.006500502, -0.000283038),
    9: (-62.992, 0.14458085, -0.29584133, 0.3940545, -0.43829196, 0.30502499, -0.11619251, 0.017890848),
    10: (-4.4292, -0.094407515, 0.21110512, -0.26283709, 0.17429639, -0.065249712, 0.0127, -0.000978),
    11: (-12.175, -0.094407515, 0.030894474, -0.00318746, 4.87197e-05, 4.19e-05, 1.46e-06, -9.85e-07),
    12: (-6.381, -0.13773148, 0.015914592, -0.002683665, 0.000183528, 2.81e-06, -6.44e-07, -3.28e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.433, 0.233, 1.581),  # 1
    (3.054, 0.048, None),
    (3.132, 0.623, 1.71),
    (20.783, 0.064, None),
    (4.454, 0.227, 1.68),  # 5
    (2.46, 0.191, None),
    (5.64, 0.539, 1.502),
    (-38.64, 0.462, None),
    (-3.959, 0.456, 1.68),
    (-6.436, 0.087, None),  # 10
    (1.617, 0.979, 1.737),
    (1.305, 0.469, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.463, None),  # 14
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
