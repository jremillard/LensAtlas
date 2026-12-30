"""Miniature camera lens, 3 elements, 3.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.8547, -0.19182, 0.15418, -0.65395, 0.50643),
    3: (-2.9572, -0.15178, -0.015283, 0.056949, -0.051828),
    4: (0.0, 0.056577, 0.032526, -0.019586, 0.0022295),
    5: (-6.2752, 0.042023, 0.041358, 0.0045499, -0.0091887),
    6: (0.0, -0.039926, 0.035414, -0.019119, 0.0025213),
    7: (0.0, 0.044096, -0.013953, -0.0011535, -0.00013319),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (-3.756, 1.197, 1.52542),
    (-0.7727, 0.1, None),
    (6.21, 0.6, 1.58423),
    (0.9511, 0.5038, None),  # 5
    (4.5116, 0.7107, 1.52542),
    (29.5761, 0.7, None),
    (0.0, 1.0, 1.51633),
    (0.0, 0.3371, None),  # 9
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
