"""Miniature camera lens, 6 elements, 4.283 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.026, -0.0217, 0.0173, -0.0418),
    3: (0.0, -0.0208, -0.0215, -0.0371, -0.0303),
    4: (0.0, -0.0591, -0.00689, -0.0504, -0.0383),
    5: (0.0, -0.145, 0.0197, -0.0132, 0.0103),
    6: (0.0, -0.0781, -0.0149, 0.0398, -0.00835),
    7: (0.0, -0.0786, -0.051, 0.0129, 0.00975),
    8: (0.0, -0.0508, 0.0396, 0.0387, -0.00919),
    9: (0.0, -0.0734, 0.064, -0.0037, 0.00318),
    10: (0.0, -0.0676, -0.0323, 0.0108, -0.0133),
    11: (0.0, 0.0995, -0.0577, 0.0165, -0.0029),
    12: (0.0, 0.0254, -0.091, 0.0433, -0.00728),
    13: (0.0, -0.105, 0.0158, -0.00128, -3.77e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (3.766, 0.442, 1.544),
    (-8.268, 0.05, None),
    (6.263, 0.34, 1.544),
    (6.596, 0.18, None),  # 5
    (28.489, 0.593, 1.544),
    (-3.734, 0.18, None),
    (-1.718, 0.324, 1.632),
    (-10.508, 0.242, None),
    (9.953, 1.002, 1.563),  # 10
    (-1.666, 0.647, None),
    (-2.366, 0.3, 1.501),
    (2.706, 0.3, None),
    (0.0, 0.3, 1.516),
    (0.0, 0.6, None),  # 15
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
