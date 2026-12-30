"""Dot projector lens, 3 lenses, 3.7 mm, NA 0.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.818, -0.979, 13.3, -88.1, 324.0, -453.0),
    2: (-2.37, -1.37, 24.3, -237.0, 1200.0, -2280.0),
    3: (0.821, -2.8, -18.3, 462.0, -4070.0, 19300.0),
    4: (-90.092, -2.16, 4.17, 23.1, -143.0, 290.0),
    5: (-46.983, 0.0126, -0.496, 1.19, -1.12, 0.456),
    6: (0.193, 0.0803, -0.0947, -0.0138, 0.312, -0.177),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.646, 0.395, 1.616),  # 1
    (1.289, 0.823, None),
    (-0.513, 0.266, 1.507),
    (14.889, 0.657, None),
    (5.288, 0.525, 1.616),  # 5
    (-1.233, 0.35, None),
    (0.0, 300.0, None),  # 7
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
