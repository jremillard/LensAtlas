"""Miniature camera lens, 3 elements, 1.38 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.068  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.355, 0.60336, 78.064, -8649.7, 473320.0, -15542000.0, 301850000.0, -3285000000.0, 16981000000.0, -23641000000.0),
    2: (16.288, -0.96291, -92.608, 10699.0, -771890.0, 32943000.0, -841710000.0, 12582000000.0, -100630000000.0, 331090000000.0),
    4: (-0.3165, 7.3443, 162.08, -21279.0, 2040200.0, -116430000.0, 4125600000.0, -88394000000.0, 1049700000000.0, -5310400000000.0),
    5: (-6.3116, -6.0684, 38.863, 3803.3, -178700.0, 4464300.0, -67220000.0, 609860000.0, -3036400000.0, 6286500000.0),
    6: (38.2532, -1.913, -67.653, 3369.2, -99623.0, 1883400.0, -22616000.0, 167100000.0, -684340000.0, 1179300000.0),
    7: (-75.7763, -2.2222, 3.3439, 35.268, -830.14, 7942.5, -44111.0, 142260.0, -237560.0, 144790.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.5314, 0.3094, 1.54),  # 1
    (-1.1808, 0.03, None),
    (0.0, 0.1635, None),
    (-0.2479, 0.232, 1.67),
    (-0.4205, 0.03, None),  # 5
    (-2.3188, 0.288, 1.66),
    (-3.6395, 3.2516, None),  # 7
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
