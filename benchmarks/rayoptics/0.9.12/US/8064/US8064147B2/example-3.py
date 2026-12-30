"""Miniature camera lens, 6 elements, 2.999 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (2.82, -0.165, -0.035, -0.4, -0.109, 0.0),
    4: (30.0, -0.0698, -0.00673, -0.0118, 0.268, 0.0),
    5: (-6.19, -0.326, 0.684, 0.406, -1.08, 0.622),
    8: (0.299, -0.0561, 0.473, 0.000618, 0.0222, 0.0831),
    9: (-19.6, -0.269, 0.131, -0.0104, -0.0608, 0.037),
    12: (-6.46, -0.15, 0.0759, -0.0443, 0.013, -0.00157),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.517, 0.165, 1.515),  # 1
    (0.0, 0.3, 1.516),
    (0.0, 0.089, 1.515),
    (-7.691, 0.411, None),
    (-1.239, 0.05, 1.541),  # 5
    (0.0, 0.3, 1.516),
    (0.0, 0.2, 1.515),
    (-1.405, 0.375, None),
    (2.059, 0.131, 1.515),
    (0.0, 0.5, 1.516),  # 10
    (0.0, 0.05, 1.515),
    (1.244, 1.025, None),
    (0.0, -0.004923, None),  # 13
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
