"""Miniature camera lens, 6 elements, 5.3 mm, f/2.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.12768, -0.0083803, 0.033163, -0.067474, 0.064743, -0.029231, 0.0040844, -0.00010446),
    3: (-1.0, -0.039349, 0.096759, -0.13155, 0.11182, -0.057033, 0.011184, -1.471e-05),
    4: (-40.077, -0.11695, 0.18471, -0.18452, 0.13424, -0.065387, 0.014496, 0.00011523),
    5: (-17.837, 0.012503, 0.015127, 0.0027988, -0.00078253, -0.0038154, 0.0036849, -9.4458e-13),
    6: (-72.368, -0.017641, 0.016113, -0.061359, 0.097502, -0.083246, 0.038859, -0.0070622),
    7: (-1.0, -0.027393, 0.043108, -0.074725, 0.061295, -0.024982, 0.0040233, 0.00022135),
    8: (0.24536, -0.02012, 0.20705, -0.3283, 0.25237, -0.10838, 0.025571, -0.0026726),
    9: (-8.8366, 0.014075, 0.0058864, -0.04692, 0.031447, -0.0056323, -0.00057787, 0.00018519),
    10: (-9.4452, 0.094789, -0.20077, 0.17709, -0.11395, 0.046183, -0.010445, 0.00098878),
    11: (-9.9221, 0.020937, -0.0345, 0.006906, 0.00077911, -0.00062942, 0.00010654, -6.1029e-06),
    12: (-1.0, -0.12379, 0.034462, -0.0033927, -0.00019254, 7.4794e-05, -6.3572e-06, 1.8435e-07),
    13: (-2.1644, -0.082997, 0.024327, -0.0059157, 0.00098912, -9.9061e-05, 5.2884e-06, -1.1631e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.35, None),  # 1
    (1.985, 0.679, 1.544),
    (-97.576, 0.095, None),
    (8.714, 0.269, 1.634),
    (2.601, 0.428, None),  # 5
    (7.829, 0.715, 1.544),
    (0.0, 0.559, None),
    (-2.965, 0.251, 1.634),
    (-2.802, 0.035, None),
    (2.955, 0.381, 1.544),  # 10
    (2.296, 0.455, None),
    (5.782, 1.163, 1.53),
    (2.719, 0.3, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.471, None),  # 15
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
