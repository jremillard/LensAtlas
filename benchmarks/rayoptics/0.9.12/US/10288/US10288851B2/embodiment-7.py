"""Infrared lens, 4 elements, 1.697 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.085  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.60776, -0.1353, 0.5767, -1.4823, -6.724, 32.157, -32.192),
    4: (130.75, 0.11483, -2.5576, 14.563, -44.376, 64.593, -29.79),
    5: (3.3804, -0.17176, -5.3634, 26.733, -71.231, 120.3, -82.568),
    6: (-0.73601, -2.1319, 13.916, -42.475, 70.267, -57.655, 18.41),
    7: (-0.41389, -2.0462, 19.555, -61.526, 102.78, -88.429, 31.389),
    8: (-2.0049, 0.70824, -2.9204, 6.9669, -11.286, 10.296, -3.6368),
    9: (-7.0955, 0.023388, -1.338, 2.1088, -1.4155, 0.45819, -0.05875),
    10: (-3.3474, -0.25029, -0.037454, 0.16118, -0.1012, 0.02514, -0.0020208),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.058, None),  # 1
    (0.0, -0.058, None),
    (1.263, 0.428, 1.5275),
    (12.374, 0.329, None),
    (-1.596, 0.523, 1.6157),  # 5
    (-0.681, 0.032, None),
    (-0.696, 0.348, 1.5275),
    (-0.684, 0.03, None),
    (1.037, 0.301, 1.5275),
    (0.501, 0.735, None),  # 10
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
