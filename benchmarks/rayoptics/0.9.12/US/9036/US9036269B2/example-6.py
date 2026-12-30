"""Miniature camera lens, 5 elements, 0.89 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.045  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.3524498, -0.1044993, 0.008048027, -0.0003174982, -0.003391149, 0.001635585, 0.0001552534, -6.014004e-05, -1.387944e-05, -4.003721e-06, -1.737582e-06, 1.118464e-06, -7.032009e-08, 5.981e-08, 1.546138e-09, -6.107714e-09, -8.779158e-10, 3.396878e-10),
    4: (-1.0, 0.7989919, -0.5663033, 0.2382772, 0.4323168, -0.08412983, -0.3533945, -0.07439558, 0.09539393, 0.07700832, -0.01350166, 0.01908142, -0.01050076, -0.004835253, -0.008781092, 0.001622368, 0.001372453, 0.002029179, -0.0009366952),
    5: (-1.0, 0.365115, -0.41303, 0.3849733, 0.0716368, -0.4238448, 0.3310835, -0.1108394, 0.03830496, -0.03550636, 0.01008123, -0.006452826, 0.006189673, 0.004621763, 0.001551225, -0.003391123, -0.000193551, -0.0006763937, 0.0005831153),
    6: (-1.0, -0.04655623, 0.3429548, -0.4530138, 0.03098542, 0.8003525, -0.5792977, -0.06312032, -0.2349675, 0.1912835, 0.9258604, -1.532484, 0.9534326, -0.5898509, 0.6925632, -1.022029, 0.2165629, 1.206105, -0.7387666),
    8: (-1.0, -0.1623173, 1.512853, -8.157718, 28.06116, -60.6127, 119.6912, -400.3859, 795.4933, 1175.057, -8629.28, 14047.58, -5284.112, 6189.004, -39389.52, 18321.55, 101778.0, -148750.1, 60389.08),
    9: (-1.0, -0.0911181, 0.07762031, 1.976173, -4.237071, 1.846252, 1.131017, 1.722891, -2.135716, -5.591724, 8.177616, -2.360695, -0.2254872, -0.3138562, 0.2629516, -1.269368, 1.417278, -0.2698764, -0.09408334),
    10: (-1.0, -0.004879146, -0.5097085, 2.813067, -4.679813, 1.983409, 0.7826555, 1.218952, -1.020532, -5.820776, 8.005213, -1.893193, -0.1963544, -0.8770561, -0.07417069, -0.5162215, 1.142494, -0.257536, -0.08922199),
    11: (-1.0, 0.04663454, -0.6308846, 2.349505, -4.187304, 2.228751, 1.04034, 1.295411, -1.816854, -5.828777, 7.809661, -1.798908, 0.001920924, -0.7094354, 0.09144957, -0.4901532, 0.8734231, -0.3563668, 0.02907484),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.408, 1.4, 1.7725),  # 1
    (4.0, 2.475, None),
    (-1.278, 1.079, 1.53391),
    (-4.751, 0.435, None),
    (5.334, 1.916, 1.6335),  # 5
    (45.812, 0.356, None),
    (0.0, 0.049, None),
    (6.161, 1.589, 1.53391),
    (-0.74, 0.08, None),
    (-0.9, 0.441, 1.6335),  # 10
    (-1.361, 2.012258, None),  # 11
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
