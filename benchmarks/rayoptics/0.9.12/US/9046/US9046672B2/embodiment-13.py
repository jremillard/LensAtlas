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
    2: (0.0, -0.0172, 0.00804, -0.00918, -0.0163),
    3: (0.0, -0.146, 0.103, -0.101, -0.00192),
    4: (0.0, -0.231, 0.0613, -0.0576, -0.0418),
    5: (0.0, -0.226, -0.0447, 0.0397, -0.000793),
    6: (0.0, -0.125, -0.0646, 0.0339, 0.0202),
    7: (0.0, 0.00766, -0.014, -0.00764, 0.00638),
    8: (0.0, 0.113, 0.0336, 0.00454, 5.67e-05),
    9: (0.0, -0.0305, 0.0526, -0.000159, -0.00391),
    10: (0.0, -0.0825, 0.00705, -0.00365, 0.000273),
    11: (0.0, 0.0991, -0.0656, 0.0219, -0.00289),
    12: (0.0, 0.0349, -0.0959, 0.0451, -0.00724),
    13: (0.0, -0.102, 0.0168, -0.00161, 6.67e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (2.373, 0.431, 1.544),
    (5.456, 0.151, None),
    (3.291, 0.435, 1.544),
    (7.298, 0.13, None),  # 5
    (-11.917, 0.486, 1.544),
    (-1.881, 0.153, None),
    (-1.322, 0.399, 1.632),
    (-8.22, 0.254, None),
    (6.739, 0.98, 1.583),  # 10
    (-1.743, 0.581, None),
    (-2.388, 0.3, 1.555),
    (2.818, 0.3, None),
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
