"""Camera lens, 5 elements, 5.15 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-6591640.0, 0.000631006, 6.5452e-06, 2.02951e-07, -1.9766e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.056, 0.7, 1.7725),  # 1
    (3.607, 4.63, None),
    (7.226, 1.6, 1.7725),
    (-10.376, 1.47, None),
    (0.0, 1.92, None),  # 5
    (-3.473, 0.7, 1.84666),
    (13.127, 0.14, None),
    (49.048, 2.1, 1.7725),
    (-4.326, 0.2, None),
    (6.639, 2.5, 1.62299),  # 10
    (-705.127, 2.24, None),
    (0.0, 2.5, 1.51633),
    (0.0, 0.997264, None),  # 13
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
