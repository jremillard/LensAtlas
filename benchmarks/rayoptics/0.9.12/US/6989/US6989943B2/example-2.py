"""Zoom lens, 9 elements, 5.95 to 21.15 mm, f/2.88 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d12, d15, d19
    1: (26.07, 4.24, 4.52, 1.39093),
    2: (6.65, 3.26, 14.71, 1.382396),
    3: (2.2, 3.81, 22.81, 1.3655),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.771857, -2.03945e-05, -1.32341e-06, 1.04369e-08, -1.17459e-10),
    10: (-0.917419, -8.46495e-05, -3.23223e-06, -8.9485e-09, -2.69598e-09),
}  # fmt: skip


def rows(d6, d12, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (46.505, 1.7, 1.80238),  # 1
        (9.768, 2.06, None),
        (30.269, 1.0, 1.834807),
        (9.092, 2.34, None),
        (13.317, 2.7, 1.84666),  # 5
        (56.052, d6, None),
        (0.0, 0.8, None),
        (9.093, 2.3, 1.583126),
        (-208.028, 1.03, None),
        (10.548, 3.22, 1.72727),  # 10
        (-10.133, 0.7, 1.72825),
        (5.915, d12, None),
        (16.333, 0.6, 1.772499),
        (10.267, 2.08, 1.48749),
        (-48.745, d15, None),  # 15
        (21.822, 1.65, 1.581439),
        (-1220.307, 1.0, None),
        (0.0, 2.4, 1.51633),
        (0.0, d19, None),  # 19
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
