"""Miniature camera lens, 6 elements, 3.384 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.047798, 0.057753, -1.1512, 7.9342, -32.27, 72.125, -72.064, -4.9931, 44.866),
    2: (0.0, -0.05873, 0.20868, -1.3262, 4.4556, -11.044, 18.521, -18.045, 7.3495, 0.13002),
    3: (0.0, -0.11682, 0.33878, -1.1306, 0.43123, 7.0871, -26.172, 46.183, -43.094, 16.724),
    4: (0.0, -0.16344, 0.16118, -0.28841, -0.3705, 1.6723, -2.7316, 2.4492, -1.2425, 0.29633),
    5: (0.0, -0.12274, -0.41027, 1.145, -2.6661, 4.3001, -4.6859, 2.6492, -0.28752, -0.18907),
    6: (0.0, 0.063506, -0.4692, 0.64554, -0.7692, 0.96786, -1.0567, 0.7898, -0.32561, 0.054697),
    7: (0.0, 0.16687, -0.029756, -0.47422, 0.46594, 0.37906, -0.85713, 0.54892, -0.1481, 0.012351),
    8: (0.0, -0.32687, 0.64225, -1.0544, 1.2388, -1.1126, 0.803, -0.41882, 0.13395, -0.019155),
    9: (0.0, 0.014766, -0.00058591, -0.26992, 0.35597, -0.25511, 0.11254, -0.029883, 0.0043699, -0.00027136),
    10: (0.0, 0.74176, -1.1823, 1.1327, -0.79088, 0.40193, -0.1431, 0.033287, -0.0044741, 0.00026038),
    11: (-1.2042, -0.32779, -0.048574, 0.24186, -0.16615, 0.055076, -0.009718, 0.00085492, -2.3696e-05, -1.2583e-06),
    12: (-2.972, -0.30343, 0.22082, -0.10357, 0.031307, -0.0050332, 2.248e-05, 0.00014002, -2.1904e-05, 1.1054e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.045, 0.903, 1.5352),  # 1
    (-1.831, 0.068, None),
    (-2.961, 0.3, 1.6013),
    (6.767, 0.305, None),
    (5.224, 0.3, 1.6332),  # 5
    (10.7, 0.195, None),
    (-1.939, 0.571, 1.5506),
    (-2.216, 0.14, None),
    (1.894, 0.349, 1.5352),
    (-23.726, 0.249, None),  # 10
    (1.559, 0.3, 1.6049),
    (0.731, 0.337, None),
    (0.0, 0.21, 1.5163),
    (0.0, 0.61, None),  # 14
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
