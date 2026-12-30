"""Projection lens, 12 elements, 16.37 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.82  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -1.95e-06, -1.88e-07, -6.49e-09, 2.97e-10),
    15: (4.423444, 4.9e-05, 4.49e-08, -1.42e-08, 3.97e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (77.88278, 3.39, 1.626),  # 1
    (0.0, 0.1, None),
    (50.40875, 1.8, 1.589),
    (17.52816, 5.7, None),
    (0.0, 1.8, 1.488),  # 5
    (23.09288, 4.87, None),
    (-41.2732, 1.2, 1.806),
    (55.10397, 6.33, None),
    (-213.807, 4.03, 1.581),
    (-26.4586, 0.1, None),  # 10
    (26.92007, 3.91, 1.648),
    (175.6295, 24.08, None),
    (0.0, 6.99, None),
    (80.0, 2.33, 1.515),
    (-27.3385, 0.1, None),  # 15
    (-138.107, 3.7, 1.497),
    (-10.6385, 0.6, 1.785),
    (73.32054, 2.27, None),
    (-31.28, 0.8, 1.7),
    (31.28, 5.38, 1.497),  # 20
    (-22.5295, 0.1, None),
    (300.0, 5.42, 1.847),
    (-21.9708, 24.85, None),
    (0.0, 15.0, 1.516),
    (0.0, 0.65, 1.488),  # 25
    (0.0, 1.5, None),  # 26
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
