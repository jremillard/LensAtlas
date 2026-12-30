"""Miniature camera lens, 6 elements, 4.337 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.17591, -0.012477833, 0.005198362, -0.012933729, 0.014383859, -0.010048622, 0.003637245, -0.00124),
    2: (3.1745, -0.025235995, -0.047144399, 0.0379711, 0.005415442, -0.013572694, 0.00322475, -0.001633756),
    3: (-2.9114, 0.01302129, -0.036987024, 0.008273714, 0.044838512, -0.024092733, -0.001280846, -0.000325796),
    4: (1230.3, -0.014439056, 0.009774461, -0.12877672, 0.074622827, 0.014938798, -0.014690842, 0.000307616),
    5: (9.6957, -0.12065271, 0.003463642, -0.036793957, -0.031845775, 0.086869443, -0.03116562, 0.000156177),
    6: (-14.375, -0.018460027, 0.034976338, -0.12918999, 0.19533104, -0.13044308, 0.032423361, 0.000836504),
    7: (-74.663, -0.030904441, -0.012528352, 0.073232049, -0.056637296, -0.001272498, 0.0257, -0.0131),
    8: (26.854, -0.022049379, -0.064707325, 0.13047201, -0.097086154, 0.041563969, -0.00733, -0.000119),
    9: (-43.686, 0.10882482, -0.29071632, 0.39538196, -0.43805247, 0.305, -0.116, 0.0181),
    10: (-82.501, -0.10185519, 0.2071644, -0.2625293, 0.175, -0.0652, 0.0127, -0.000986),
    11: (-6.0999, -0.10185519, 0.029180597, -0.003471507, 4.24816e-05, 4.70635e-05, 2.76e-06, -1.04e-06),
    12: (-4.8951, -0.1319186, 0.016899313, -0.00264651, 0.000189, 2.7e-06, -7.83e-07, -7.97e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0, 0.434, 1.7101),  # 1
    (3.391, 0.058, None),
    (5.069, 0.516, 1.5284),
    (45.421, 0.034, None),
    (6.209, 0.247, 1.6471),  # 5
    (2.632, 0.235, None),
    (9.74, 0.414, 1.526),
    (-9.918, 0.377, None),
    (-3.874, 0.477, 1.6503),
    (-8.85, 0.336, None),  # 10
    (1.118, 0.692, 1.536),
    (0.989, 0.611, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.607, None),  # 14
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
