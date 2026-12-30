"""Miniature camera lens, 7 elements, 2.462 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 4
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-16.081, -0.011705, 0.00095212, 0.0002476, -0.00029925, 0.00013727, -3.8703e-05, 6.6758e-06, -6.3489e-07, 2.5409e-08),
    4: (-6.4926, -0.0045585, -0.00049969, 0.0005847, -0.00030448, 9.8379e-05, -2.0629e-05, 2.7439e-06, -2.0971e-07, 6.9884e-09),
    5: (1.2641, 0.018272, -0.012094, 0.014832, -0.013823, 0.00085351, 0.0015605, -0.00027332, 0.0, 0.0),
    6: (2.0211, 0.078013, -0.093693, 0.08676, -0.039478, -0.0055784, 0.0069812, -0.0011229, 0.0, 0.0),
    7: (90.0, 0.027065, -0.090892, 0.072353, 0.013981, -0.046181, 0.020215, -0.00092281, -0.0012753, 0.00022739),
    8: (-3.0351, -0.020722, -0.028754, 0.042497, -0.0060865, -0.0023848, 0.0002576, 6.7348e-05, 1.9419e-05, -5.4964e-06),
    9: (42.579, 0.013497, 0.011888, 0.027003, -0.056155, 0.043959, -0.018683, 0.0045067, -0.00058182, 3.1318e-05),
    10: (66.879, 0.013469, 0.050809, 0.0030233, -0.04782, 0.037884, -0.014794, 0.0032398, -0.00037913, 1.8404e-05),
    11: (43.916, -0.028462, 0.056888, -0.041005, 0.015551, -0.0033414, 0.00040352, -2.552e-05, 6.454e-07, 1.2849e-09),
    12: (-4.5591, -0.032137, 0.026309, -0.0070168, 0.0010626, -0.00011148, 9.2168e-06, -5.8171e-07, 2.215e-08, -3.4693e-10),
    13: (8.9434, -0.16272, 0.080853, -0.023476, 0.0044676, -0.00056673, 4.7214e-05, -2.4632e-06, 7.2171e-08, -8.9321e-10),
    14: (-17.497, -0.062812, 0.024942, -0.0061841, 0.0010154, -0.00011235, 8.1603e-06, -3.652e-07, 9.0007e-09, -9.2811e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.864, 0.8, 1.6779),  # 1
    (2.77, 2.612, None),
    (-5.749, 1.62, 2.18),
    (-4.458, 1.525, None),
    (2.865, 0.693, 1.5357),  # 5
    (-4.113, 0.184, None),
    (19.457, 0.36, 1.661),
    (4.556, 0.347, None),
    (-8.735, 0.35, 1.661),
    (-15.653, 0.133, None),  # 10
    (24.191, 1.83, 1.5444),
    (-4.887, 0.5, None),
    (10.745, 0.46, 1.661),
    (2.825, 0.2, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.544, None),  # 16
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
