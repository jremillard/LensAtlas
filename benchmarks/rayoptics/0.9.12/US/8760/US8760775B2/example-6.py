"""Miniature camera lens, 5 elements, 3.79 mm, f/2.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-15.36364, -0.2465549, 4.518494, -24.94014, 65.73909, 291.5458, -3530.001, 15270.55, -35987.22, 43914.55, -7102.739, -59242.91, 87501.59, -54312.14, 13151.29),
    2: (-59.62706, -0.1093454, 0.2880551, -1.033831, -1.154803, 7.826817, 15.35957, -130.9945, 259.6543, -190.6834, 69.83896, -241.5256, 367.9241, -123.9724, -36.76296),
    3: (-96.65224, 0.1545711, -2.328498, 2.719506, 18.80978, -71.50975, 81.83843, 81.5726, -400.6137, 653.3282, -578.8497, 35.11107, 582.5698, -591.2281, 188.1402),
    4: (5.802951, 0.03794008, -0.6537435, 0.07821801, 9.060856, -30.92614, 65.93876, -88.43603, 54.87128, -13.21666, 109.4969, -329.9196, 424.9637, -270.8199, 69.39563),
    5: (-101.0, -0.07600864, 0.4203055, -3.995954, 10.97751, -10.78898, -8.222623, 32.55882, -17.1341, -26.27058, -13.52425, 117.7546, -106.6045, 13.47545, 11.51753),
    6: (-3.121456, 0.008791795, -0.42937, 0.3422301, -2.265731, 9.217024, -13.23308, -2.018529, 27.50405, -31.27615, 14.81214, 0.9576361, -16.30911, 20.4227, -7.762393),
    7: (-100.5514, -0.1643057, 0.2190063, -2.191644, 3.070719, 1.899029, -5.201129, -12.80504, 30.50111, -7.591167, -28.18602, 29.37473, -14.2341, 6.500149, -1.988468),
    8: (-12.17999, -0.3621806, 0.1848603, -0.452541, 0.09170343, 0.4924981, -0.7364388, 0.9618025, -1.106511, 0.6411211, 0.004072528, -0.1258509, 0.004182543, 0.02007294, -0.003857535),
    9: (-35.41627, 0.007358342, -1.031968, -0.03615432, 1.745557, -0.7181677, -0.6381234, 0.2733186, 0.1674303, -0.02187469, -0.04898634, -0.01962145, 0.03350212, -0.01165323, 0.001344595),
    10: (-4.35129, -0.08389041, -0.9220507, 1.053574, 0.2592836, -0.821188, 0.2366505, 0.08865888, 0.01029488, -0.0478021, 0.008976945, 0.003218262, -0.0001996633, -0.0004360549, 7.66706e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.1938, 0.4383, 1.533914),  # 1
    (-49.9575, 0.1, None),
    (-2.2631, 0.3499, 1.633506),
    (33.9414, 0.1217, None),
    (2.8588, 0.4173, 1.533914),  # 5
    (14.7368, 0.6794, None),
    (5.0375, 0.4999, 1.53),
    (0.9151, 0.0999, None),
    (1.2023, 0.4101, 1.533914),
    (1.8905, 0.4, None),  # 10
    (0.0, 0.1, 1.51633),
    (0.0, 0.316922, None),  # 12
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
