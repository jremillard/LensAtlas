"""Miniature camera lens, 7 elements, 5.713 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.082093, -0.00081633, 0.0039786, -0.0052071, 0.0042802, -0.0019866, 0.00046156, -1.625e-05, -1.3784e-05, 1.9307e-06),
    2: (-19.15, -0.037439, 0.039463, -0.02586, 0.011319, -0.0028995, 0.00014969, 0.00015332, -4.6247e-05, 4.5101e-06),
    3: (-16.504, -0.047731, 0.038902, -0.0081557, -0.013449, 0.016339, -0.0091967, 0.0029849, -0.00053453, 4.1511e-05),
    4: (-4.8728, -0.028333, 0.017863, 0.01682, -0.041301, 0.041339, -0.024696, 0.0090323, -0.001867, 0.00016827),
    5: (-30.0, -0.046815, 0.0036493, -0.0020551, -0.0025957, 0.0015801, 0.00017379, -0.00055782, 0.00021559, -2.574e-05),
    6: (-27.098, -0.022539, -0.029608, 0.032495, -0.023622, 0.012679, -0.0052725, 0.0015425, -0.00026302, 1.9269e-05),
    7: (16.915, 0.0085595, -0.042365, 0.036046, -0.015416, 0.0033249, -0.00019682, -5.2074e-05, 1.007e-05, -5.2657e-07),
    8: (-30.0, -0.010038, -0.0046549, -0.00075989, 0.0015471, -0.00028618, -9.1461e-06, -1.3912e-05, 7.606e-06, -7.9253e-07),
    9: (11.47, -0.032009, 0.030521, -0.023489, 0.010602, -0.0033978, 0.00078708, -0.00012304, 1.1226e-05, -4.3844e-07),
    10: (9.1343, -0.10582, 0.069896, -0.032052, 0.0095743, -0.0019738, 0.00029289, -3.0219e-05, 1.9001e-06, -5.3552e-08),
    11: (-3.2981, -0.007045, -0.0024772, -0.0058032, 0.0030794, -0.000806, 0.00012671, -1.1755e-05, 5.8841e-07, -1.2248e-08),
    12: (-2.0236, 0.076718, -0.058256, 0.019273, -0.0040997, 0.0005961, -5.8825e-05, 3.7524e-06, -1.3908e-07, 2.2708e-09),
    13: (-26.82, -0.048049, 0.007746, 0.00082873, -0.00042302, 6.3421e-05, -5.1429e-06, 2.4216e-07, -6.2446e-09, 6.8398e-11),
    14: (-14.672, -0.030791, 0.0036531, 0.00018644, -0.00018034, 3.4085e-05, -3.2618e-06, 1.7363e-07, -4.903e-09, 5.7405e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.594, 0.978, 1.5444),  # 1
    (9.139, 0.112, None),
    (4.108, 0.251, 1.67),
    (3.181, 0.701, None),
    (66.145, 0.369, 1.67),  # 5
    (7.487, 0.049, None),
    (11.723, 0.698, 1.5444),
    (-15.842, 0.364, None),
    (9.405, 0.461, 1.6153),
    (9.229, 0.269, None),  # 10
    (1.994, 0.477, 1.5444),
    (4.024, 1.125, None),
    (-5.654, 0.42, 1.5661),
    (4.826, 0.276, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.391, None),  # 16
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
