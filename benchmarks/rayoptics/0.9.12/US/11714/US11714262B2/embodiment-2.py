"""Camera lens, 5 elements, 3.304 mm, f/2.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-15.465, 0.2075, 0.30076, -8.0666, 62.86, -288.47, 824.73, -1439.6, 1404.1, -586.76),
    2: (77.588, 0.28187, -4.2428, 18.379, -48.956, 93.188, -126.02, 114.85, -64.631, 17.585),
    3: (170.66, 0.55486, -5.014, 16.74, -30.114, 28.534, -0.97304, -30.909, 31.643, -10.432),
    4: (99.0, 0.477, -1.8596, 2.0866, 4.565, -27.343, 53.926, -56.915, 31.914, -7.519),
    5: (250.0, -0.10645, 0.31797, -1.1896, 3.2782, -7.0038, 11.256, -12.836, 8.6654, -2.4672),
    6: (-19.469, -0.43126, 0.80034, -2.2302, 5.7693, -10.921, 13.765, -10.883, 4.7859, -0.85883),
    7: (-11.261, 0.13236, -0.6874, 1.5876, -2.3267, 2.0228, -0.93553, 0.12039, 0.058276, -0.016427),
    8: (0.32462, 0.12892, -0.057513, 0.010135, 0.075545, -0.11481, 0.070512, -0.021883, 0.00342, -0.00021509),
    9: (-12.059, -0.74147, 0.77493, -0.53172, 0.28768, -0.11716, 0.032756, -0.0057966, 0.00058115, -2.5129e-05),
    10: (-4.2331, -0.36897, 0.41509, -0.32716, 0.18178, -0.070325, 0.018142, -0.0029275, 0.000269452, -1.0149e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.947, 1.227, 1.5444),  # 1
    (-7.696, 0.05, None),
    (-11.629, 0.22, 1.67),
    (13.942, 0.205, None),
    (-128.493, 0.24, 1.64),  # 5
    (5.576, 0.275, None),
    (2.855, 0.636, 1.5444),
    (-2.852, 0.136, None),
    (1.117, 0.333, 1.5346),
    (0.558, 0.283, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.555, None),  # 12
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
