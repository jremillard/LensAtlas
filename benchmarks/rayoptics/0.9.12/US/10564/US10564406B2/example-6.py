"""Endoscope objective, 6 elements, 0.832 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.042  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.061119, -0.030314, 0.024111),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.9113, 0.2875, 1.8061),  # 1
    (0.7315, 0.7068, None),
    (2.1993, 0.5667, 1.84666),
    (0.0, 0.0546, None),
    (0.0, 0.3696, 1.523),  # 5
    (0.0, 0.0547, None),
    (0.0, 0.0805, None),
    (-1.3843, 0.6377, 1.84666),
    (-1.328, 0.0454, None),
    (3.1708, 0.8531, 1.72916),  # 10
    (-1.0147, 0.3451, 1.92286),
    (-3.1859, 0.1151, None),
    (2.5296, 0.5493, 1.755),
    (9.7889, 0.6041, None),
    (0.0, 0.4483, 1.51633),  # 15
    (0.0, 0.4025, 1.5051),  # 16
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
