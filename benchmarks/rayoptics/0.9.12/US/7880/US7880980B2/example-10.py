"""Miniature camera lens, 4 elements, 4.623 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.330926094, -0.002511142, -0.014935151, 0.009953244, -0.0036095, 0.0),
    3: (36.35725427, 0.000185679, -0.004378826, 0.011755011, 0.005977179, 0.0),
    4: (10.10510219, -0.050910482, -0.019933459, 0.061403348, -0.019857648, 0.0),
    5: (1.185133522, -0.05642135, -0.021764678, 0.037214609, -0.013310344, 0.0),
    6: (3.658701993, 0.054178151, -0.036319035, 0.021348995, -0.006135573, 0.001163373),
    7: (-4.565030227, -0.049542658, 0.019390847, -0.006930164, 0.004564656, -0.00089838),
    8: (-6.199804335, -0.090159362, 0.018340581, 9.35332e-05, -0.000381023, 1.93548e-05),
    9: (-5.239206897, -0.06093361, 0.015282104, -0.003253621, 0.00045016, -3.07043e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.12, None),  # 1
    (2.28, 0.9, 1.49861),
    (-8.033, 0.11, None),
    (4.579, 0.36, 1.5906),
    (1.958, 0.89, None),  # 5
    (-3.703, 0.84, 1.52777),
    (-1.022, 0.17, None),
    (3.282, 0.4, 1.52777),
    (0.911, 0.6, None),
    (0.0, 0.21, 1.51893),  # 10
    (0.0, 1.077, None),
    (0.0, 0.029229, None),  # 12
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
