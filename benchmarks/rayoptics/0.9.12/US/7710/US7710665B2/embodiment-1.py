"""Miniature camera lens, 5 elements, 5.686 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.69117234, -0.00018853279, -0.0012652153, 0.0015392294, -0.0027466579, 0.0, 0.0),
    2: (5.0546153, 0.0039975578, -0.0064048439, 0.0048814698, -0.0038993474, 0.0, 0.0),
    6: (-30.965193, -0.00097251149, -0.018413714, -0.0024845336, 0.0029357524, -0.00073399888, 0.0),
    7: (-7.957998, -0.072312563, 0.024649754, -0.010068218, 0.0016019546, 9.6125115e-05, 0.0),
    8: (-111.15667, -0.077440323, 0.0098133269, 0.005582738, -0.0020210129, 0.00025215715, -1.1173052e-05),
    9: (-8.2783309, -0.050290519, 0.01228215, -0.0019267219, 0.00015793272, -5.9134683e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.649, 0.7, 1.583),  # 1
    (-7.776, 0.06, None),
    (-14.607, 0.65, 1.697),
    (-4.577, 0.35, 1.62),
    (3.964, 1.3, None),  # 5
    (-11.714, 0.75, 1.53),
    (-1.731, 0.45, None),
    (-4.628, 0.7, 1.53),
    (2.775, 0.6, None),
    (0.0, 0.145, 1.5168),  # 10
    (0.0, 0.82, None),  # 11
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
