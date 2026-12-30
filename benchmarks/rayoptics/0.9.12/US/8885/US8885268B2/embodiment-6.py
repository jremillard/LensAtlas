"""Miniature camera lens, 6 elements, 4.27 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.15789, 0.0013312, 0.004312, -0.0035576, -0.047508, 0.098917, -0.077515, 0.0),
    3: (9.8264, -0.10176, -0.025662, 0.031236, -0.043665, 0.044267, -0.036527, 0.0),
    4: (-20.0, -0.073988, 0.0447, 0.082757, -0.12312, 0.047237, 0.015158, 0.0),
    5: (-44.564, -0.0020147, 0.073008, 0.091472, -0.20877, 0.15351, -0.024257, 0.0),
    6: (-9.3213, -0.069483, -0.036331, -0.059184, 0.052136, 0.0011726, -9.6459e-08, 0.0),
    7: (-2.5265, -0.089538, -0.080196, -0.0011916, -0.0023481, -0.0022948, 0.00048493, 0.0),
    8: (20.0, -0.18637, -0.10089, -0.027555, 0.024508, 0.021076, 0.062486, -0.048372),
    9: (7.0462, -0.12337, -0.071589, 0.028393, 0.044011, 0.010005, 0.0010492, 0.00016203),
    10: (-4.9192, -0.054909, 0.030098, 0.079668, -0.064772, 0.00102, 0.0083706, -0.002791),
    11: (-0.90498, 0.16486, -0.045101, 0.032699, 0.0073535, -0.0069035, -0.0042722, 0.0017052),
    12: (-17.668, -0.17132, 0.093346, -0.065169, 0.038534, -0.012281, 0.0018962, -0.00011233),
    13: (-7.7301, -0.096171, 0.038148, -0.015307, 0.0044882, -0.00088722, 0.00010305, -5.2749e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.307, None),  # 1
    (1.46, 0.538, 1.535),
    (4.578, 0.1, None),
    (37.283, 0.221, 1.65),
    (3.402, 0.097, None),  # 5
    (1.787, 0.257, 1.535),
    (2.701, 0.453, None),
    (-6.238, 0.237, 1.535),
    (-4.164, 0.294, None),
    (-0.933, 0.24, 1.607),  # 10
    (-1.021, 0.121, None),
    (1.77, 0.65, 1.535),
    (1.34, 0.7, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.736, None),  # 15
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
