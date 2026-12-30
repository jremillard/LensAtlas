"""Endoscope objective, 6 elements, 1 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    1: (0.0, 0.022631),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.9125, 0.3843, 1.883),  # 1
    (0.8298, 0.9897, None),
    (0.0, 0.3843, 1.53172),
    (0.0, 0.1845, None),
    (2.9048, 0.538, 1.72825),  # 5
    (-2.9283, 0.1313, None),
    (0.0, 0.291, None),
    (5.4055, 0.701, 1.58913),
    (-0.938, 0.3075, 1.80518),
    (-1.8953, 0.2034, None),  # 10
    (2.6198, 0.538, 1.6583),
    (-11.3821, 0.3328, None),
    (-1.2309, 0.269, 1.80518),
    (-3.616, 0.3714, None),
    (0.0, 0.7686, 1.54869),  # 15
    (0.0, -0.082585, None),  # 16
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
