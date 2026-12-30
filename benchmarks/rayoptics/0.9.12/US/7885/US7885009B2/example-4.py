"""Projection lens, 4 elements, 9.9 mm, f/2.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.00011144, -2.2527e-05, 5.1184e-07, 1.1023e-09),
    10: (0.0, -6.3742e-05, -2.3335e-05, 4.9603e-07, -9.3911e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (69.822, 1.46, 1.8467),  # 1
    (-34.545, 1.2, None),
    (0.0, 2.73, None),
    (0.0, 1.91, None),
    (-4.496, 0.6, 1.8467),  # 5
    (25.212, 0.14, None),
    (200.003, 3.9, 1.7725),
    (-5.723, 0.1, None),
    (16.985, 2.56, 1.768),
    (-24.797, 2.16, None),  # 10
    (0.0, 12.0, 1.7725),
    (0.0, 2.1, 1.5163),
    (0.0, 0.007368809, None),  # 13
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
