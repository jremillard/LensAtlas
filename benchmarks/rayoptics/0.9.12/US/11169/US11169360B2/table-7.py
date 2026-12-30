"""Miniature camera lens, 4 elements, 2.73 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.9606, -0.20799, 2.5151, -26.126, 158.8, -607.33, 1463.0, -2157.9, 1779.1, -629.56),
    2: (4.5176, -0.012438, -0.38291, 3.787, -26.344, 111.38, -305.23, 523.85, -518.08, 224.98),
    3: (-99.0, -0.41376, 2.7829, -43.964, 359.32, -1792.9, 5433.0, -9584.3, 8758.2, -2984.3),
    4: (9.6033, -0.24784, 0.58699, -2.6935, 0.6009, 32.454, -127.03, 236.16, -230.07, 95.181),
    5: (-48.1845, -0.26484, 0.81007, 0.3654, -17.767, 93.578, -244.61, 357.58, -282.24, 93.712),
    6: (-5.2329, -0.63395, 1.8896, -7.3391, 27.014, -70.559, 121.22, -124.61, 68.249, -15.253),
    7: (-4.2011, -0.83833, 0.96366, -0.84794, 0.63885, -0.35308, 0.12984, -0.029836, 0.0038674, -0.00021527),
    8: (-3.8224, -0.42548, 0.47815, -0.3906, 0.21454, -0.073373, 0.013381, -0.00058211, -0.00017672, 2.0295e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.1742, 0.5964, 1.55),  # 1
    (2.9625, 0.2787, None),
    (19.8494, 0.22, 1.67),
    (4.7289, 0.1307, None),
    (-4.611, 0.4446, 1.55),  # 5
    (-1.5701, 0.4435, None),
    (1.2577, 0.3959, 1.55),
    (0.8082, 0.3631, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.2772, None),  # 10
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
