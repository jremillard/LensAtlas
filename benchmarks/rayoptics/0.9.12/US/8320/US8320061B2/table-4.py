"""Miniature camera lens, 4 elements, 2.1 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.9528, 0.0337, -0.3378, 0.8674, -1.1926),
    2: (0.0, -0.0133, 0.2631, -0.2321, 0.0166),
    3: (-0.4449, 0.0234, 1.0304, -1.2914, 0.8898),
    4: (5.6025, -0.124, 0.3135, -0.2691, 0.1051),
    5: (0.0, 0.0308, -0.1017, 0.2053, -0.096),
    6: (-0.8711, 0.2, -0.0737, 0.0745, -0.0043),
    7: (-4.5543, -0.1278, -0.0222, 0.0558, -0.0368),
    8: (-3.101, -0.1884, 0.1247, -0.0558, 0.0081),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.16, 0.94, 1.54),  # 1
    (-1.09, 0.16, None),
    (-0.73, 0.3, 1.63),
    (-2.81, 0.05, None),
    (-2.09, 0.65, 1.53),  # 5
    (-0.77, 0.05, None),
    (1.16, 0.47, 1.53),
    (0.67, 0.42, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.37, None),  # 10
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
