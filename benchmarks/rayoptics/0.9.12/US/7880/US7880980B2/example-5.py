"""Miniature camera lens, 4 elements, 4.639 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.627124719, -0.006076292, -0.01554251, 0.007307007, -0.008353481, -0.000690151, 0.0, 0.0),
    3: (47.12870907, -0.007494097, -0.011294447, 0.011847031, 0.010751986, -0.005072631, 0.0, 0.0),
    4: (8.862108872, -0.052663425, -0.020553872, 0.062249167, -0.019046364, 0.001453947, 0.000357235, -0.002799742),
    5: (1.226249583, -0.055331583, -0.021687259, 0.037349708, -0.012057183, -0.000557588, -0.000142943, -0.001133818),
    6: (3.788786669, 0.051818418, -0.035361233, 0.022329655, -0.005782364, 0.000988604, -3.7167e-05, -5.09315e-06),
    7: (-4.731980572, -0.048440986, 0.019396112, -0.007028273, 0.004592618, -0.000833259, 7.87387e-06, -9.9263e-07),
    8: (-4.229112555, -0.090663633, 0.018260324, 5.35534e-05, -0.000386817, 2.1789e-05, 4.9452e-07, 1.1086e-07),
    9: (-5.227907412, -0.05997732, 0.015210502, -0.003241923, 0.000449573, -3.16807e-05, -3.99e-08, 4.485e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.12, None),  # 1
    (2.331, 0.744, 1.53367),
    (-7.73, 0.082, None),
    (4.908, 0.33, 1.6133),
    (1.976, 1.102, None),  # 5
    (-3.679, 0.834, 1.53367),
    (-1.029, 0.168, None),
    (3.323, 0.4, 1.53367),
    (0.917, 0.6, None),
    (0.0, 0.21, 1.51893),  # 10
    (0.0, 1.105, None),
    (0.0, -0.001759, None),  # 12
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
