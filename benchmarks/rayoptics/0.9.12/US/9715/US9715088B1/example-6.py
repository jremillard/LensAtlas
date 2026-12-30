"""Wide-angle lens, 6 elements, 3.63 mm, f/2.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.7492, -0.005808, -0.00081238, 9.0935e-05, -1.9596e-06, 0.0, 0.0, 0.0),
    2: (-0.78264, 0.0032856, -0.00069721, -9.5594e-05, 8.283e-05, -3.1044e-05, 0.0, 0.0),
    3: (-52.35, -0.01895, 0.0011658, -0.0012146, 0.00032382, -1.4062e-05, 0.0, 0.0),
    4: (-8.4672, -0.014844, 0.0045143, -0.00038968, 0.00023645, 9.0843e-05, 0.0, 0.0),
    6: (2.1229, -0.0070633, 0.001974, -0.0048219, 0.0030634, -0.0009173, 0.0, 0.0),
    7: (-0.39891, 0.028042, -0.025383, 0.01268, -0.0038091, 0.00047483, 0.0, 0.0),
    8: (90.0, -0.063391, 0.044838, -0.037237, 0.019025, -0.0057209, 0.00078196, -1.7945e-20),
    9: (-12.512, 0.0012476, 0.010994, -0.006664, 0.0022088, -0.00043328, 4.4802e-05, 0.0),
    10: (-72.882, -0.0092357, 0.0033671, -0.0014129, 0.0010837, -0.0002708, 1.6499e-05, 0.0),
    11: (2.4659, 2.6413e-05, -0.003301, 0.0029954, -0.001432, 0.00050653, -5.9141e-05, 0.0),
    12: (0.17041, -0.018881, -0.0019121, 0.002534, -0.00079559, 0.00015137, -1.4345e-05, 5.1916e-07),
    13: (-58.959, 0.0035862, -0.0081695, 0.0024346, -0.00044291, 4.892e-05, -2.9457e-06, 7.566e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.29, 0.559, 1.544),  # 1
    (1.691, 1.832, None),
    (-10.015, 1.723, 1.535),
    (-4.293, 0.153, None),
    (0.0, -0.08, None),  # 5
    (3.408, 1.477, 1.535),
    (-2.465, 0.152, None),
    (-30.318, 0.33, 1.639),
    (2.448, 0.35, None),
    (9.408, 0.753, 1.544),  # 10
    (-5.023, 2.004, None),
    (-3.39, 0.449, 1.544),
    (0.0, 0.3, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.181, None),  # 15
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
