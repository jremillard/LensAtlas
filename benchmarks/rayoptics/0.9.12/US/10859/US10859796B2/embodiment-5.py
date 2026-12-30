"""Miniature camera lens, 6 elements, 3.9 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.6251, 0.060555, 0.0058092, -0.03948, 0.058671, -0.052338, 0.023803, -0.0050346),
    2: (-45.0757, -0.11654, 0.1245, 0.053256, -0.31606, 0.36955, -0.20285, 0.043708),
    3: (-22.1321, -0.17228, 0.28757, 0.083, -0.62173, 0.7828, -0.43955, 0.093372),
    4: (-15.9418, 0.022603, 0.12581, 0.082631, -0.22266, 0.093248, 0.16527, -0.09776),
    5: (-63.9923, -0.12894, 0.0024952, -0.018943, 0.0036619, 0.096905, -0.19447, 0.13534),
    6: (-63.4554, -0.084146, -0.035177, 0.0072855, -0.034277, 0.064405, -0.045877, 0.015085),
    7: (-42.166, 0.03338, -0.018211, 0.025208, -0.12361, 0.12591, -0.05751, 0.01034),
    8: (-8.5973, -0.068643, 0.14479, -0.18285, 0.1219, -0.040771, 0.0054992, -8.5891e-05),
    9: (-55.6184, 0.087425, -0.15107, -0.029102, 0.098208, -0.04981, 0.010762, -0.00088214),
    10: (12.4275, 0.19566, -0.34582, 0.21208, -0.070951, 0.014058, -0.0015267, 6.826e-05),
    11: (-37.9492, -0.17476, 0.013446, 0.042603, -0.020705, 0.0043014, -0.00042969, 1.6715e-05),
    12: (-6.817, -0.17663, 0.1074, -0.040417, 0.0092473, -0.0012904, 0.00010147, -3.4208e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6868, 0.8116, 1.62),  # 1
    (5.461, 0.0715, None),
    (4.431, 0.24, 1.67),
    (2.7243, 0.3934, None),
    (17.8475, 0.4876, 1.55),  # 5
    (15.4836, 0.3593, None),
    (-10.7896, 0.5362, 1.55),
    (-1.5675, 0.03, None),
    (-14.3403, 0.3503, 1.65),
    (-15.0, 0.0775, None),  # 10
    (6.5003, 0.3368, 1.54),
    (1.2435, 0.5087, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3371, None),  # 14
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
