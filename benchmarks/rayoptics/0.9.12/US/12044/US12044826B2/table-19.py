"""Miniature camera lens, 5 elements, 5.04 mm, f/2.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1485, 0.0053915, -0.0031414, 0.027012, -0.073085, 0.11719, -0.11371, 0.065473, -0.020604, 0.0026999),
    2: (18.2522, -0.029336, 0.022835, -0.040098, 0.12886, -0.28635, 0.38026, -0.29733, 0.12613, -0.022365),
    3: (-99.0, -0.040418, 0.06488, -0.0036517, -0.088688, 0.15766, -0.15371, 0.090964, -0.029652, 0.0040716),
    4: (15.6963, -0.024571, 0.055004, 0.014741, -0.12131, 0.20202, -0.20483, 0.14569, -0.068602, 0.016585),
    5: (86.6142, -0.064868, -0.0090433, 0.052027, -0.25265, 0.61777, -0.92216, 0.82421, -0.40833, 0.087196),
    6: (-9.4556, -0.050859, -0.013438, 0.029494, -0.055575, 0.062908, -0.045922, 0.021722, -0.0062382, 0.00087198),
    7: (-81.5933, -0.0030659, -0.01534, 0.012949, -0.01085, 0.0060436, -0.0021354, 0.00045033, -5.0562e-05, 2.3082e-06),
    8: (-0.4567, 0.0096923, -0.008372, 0.0045404, -0.0022595, 0.00086869, -0.00021245, 3.0818e-05, -2.4171e-06, 7.8967e-08),
    9: (-99.0, -0.1616, 0.060164, -0.014101, 0.0027256, -0.00042065, 4.5552e-05, -3.1167e-06, 1.1986e-07, -1.9727e-09),
    10: (-6.6067, -0.06493, 0.023239, -0.0057014, 0.0010018, -0.00012406, 1.0395e-05, -5.5559e-07, 1.6986e-08, -2.2494e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9961, 0.6791, 1.55),  # 1
    (9.659, 0.1626, None),
    (-66.4409, 0.2614, 1.67),
    (6.7546, 0.3846, None),
    (-18.6094, 0.6085, 1.57),  # 5
    (-6.3209, 1.0215, None),
    (21.6827, 0.7347, 1.55),
    (-4.6515, 0.8057, None),
    (4.7288, 0.4, 1.54),
    (1.3686, 0.4153, None),  # 10
    (0.0, 0.2963, 1.52),
    (0.0, 0.291018, None),  # 12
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
