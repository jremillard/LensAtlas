"""Miniature camera lens, 4 elements, 5.54 mm, f/2.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (3.14216, -0.012089, 0.027648, -0.081647, 0.02765, 0.034848, -0.018828, -0.040905, 0.025779),
    3: (15.00753, 0.037908, -0.067878, 0.011743, 0.013739, -0.0057311, -0.014851, -0.0067008, 0.0095792),
    4: (-0.35222, 0.073512, -0.033802, -0.0020897, 0.0080265, -0.0019788, -0.012087, -0.0037764, 0.0172),
    5: (-0.63013, 0.029468, -0.041733, -0.018359, 0.0145, 0.011265, 0.0036633, 0.00053822, -0.0015887),
    6: (-6.17316, 0.050574, -0.15384, 0.038851, 0.018549, -0.00084243, -0.0030233, -0.00091872, 0.00039158),
    7: (-0.97556, 0.0097678, -0.065119, 0.0031257, 0.006027, 0.0010456, -0.00050459, -0.0002244, 5.4202e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.67472, 1.726, 1.525),  # 1
    (-1.95241, 0.5, 1.586),
    (-6.13108, 0.68, None),
    (-1.19695, 0.5, 1.586),
    (-1.85871, 0.358, None),  # 5
    (2.94676, 1.602, 1.525),
    (2.39554, 0.49, None),
    (0.0, 0.16, 1.517),
    (0.0, 0.884, None),  # 9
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
