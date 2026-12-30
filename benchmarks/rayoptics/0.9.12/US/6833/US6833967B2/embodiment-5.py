"""Camera lens, 6 elements, 5 mm, f/3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.248049, -0.00393346, -0.000886621, 0.000394119, 4.89602e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.166, 0.6, 1.51633),  # 1
    (2.623, 3.61, None),
    (5.638, 1.59, 1.6968),
    (-7.009, 1.35, None),
    (0.0, 1.77, None),  # 5
    (-2.852, 0.6, 1.84666),
    (11.229, 0.13, None),
    (30.862, 2.2, 1.804),
    (-4.193, 0.2, None),
    (10.534, 2.2, 1.7725),  # 10
    (-18.389, 1.88, None),
    (0.0, 2.2, 1.51633),
    (0.0, 1.001706, None),  # 13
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
