"""Miniature camera lens, 3 elements, 2.39 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.102, 0.1169, -1.6129, 14.8416, -65.9129, 127.8967, -45.9958),
    2: (0.0, 0.0174, 0.3375, -5.1044, 46.3957, -158.3426, 206.4591),
    3: (-0.3382, -0.0244, -1.1042, 3.5916, -3.2853, 3.4719, -0.7922),
    4: (-1.7801, -0.1036, -0.6091, 0.924, 0.2456, -1.7606, 1.4325),
    5: (0.0, -0.291, 0.0127, 0.4628, -0.7876, 0.5803, -0.2131),
    6: (-6.8201, -0.2173, 0.1796, -0.1155, 0.0463, -0.0141, 0.0021),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.61, 0.42, 1.53),  # 1
    (96.38, 0.46, None),
    (-1.09, 0.72, 1.53),
    (-0.61, 0.06, None),
    (3.8, 0.56, 1.63),  # 5
    (0.9, 0.85, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.08, None),  # 8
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
