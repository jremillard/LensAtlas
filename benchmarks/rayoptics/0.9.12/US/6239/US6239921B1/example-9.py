"""Camera lens, 5 elements, 5.08 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0032151, -6.1776e-05, -2.6559e-05),
    9: (0.0, -0.00030193, 7.0895e-05, 1.3241e-06),
    10: (0.0, 0.002531, 1.8889e-05, 7.9656e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-19.703, 1.0, 1.5251),  # 1
    (3.283, 3.321, None),
    (13.385, 1.77, 1.85),
    (-12.871, 2.615, None),
    (0.0, 1.0, None),  # 5
    (7.317, 2.546, 1.7725),
    (-6.841, 0.75, 1.75),
    (5.573, 2.042, None),
    (6.103, 2.502, 1.5251),
    (-8.403, 0.554, None),  # 10
    (0.0, 3.4, 1.5168),
    (0.0, 1.999998, None),  # 12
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
