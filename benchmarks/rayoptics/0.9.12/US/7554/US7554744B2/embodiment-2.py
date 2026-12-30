"""Zoom lens, 12 elements, 1 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -0.00663762, 0.00309178, -0.00800163, 0.00553125),
    20: (0.0, -0.0142867, -0.00522241, 0.00511481, -0.00423492),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.0861, 0.27, 1.90366),  # 1
    (7.0926, 0.923, 1.497),
    (-43.0379, 0.037, None),
    (6.6344, 0.724, 1.603),
    (40.4514, 0.168, None),  # 5
    (33.3053, 0.112, 1.883),
    (1.8894, 0.762, None),
    (-7.1286, 0.13, 1.883),
    (7.6737, 0.186, None),
    (4.3547, 0.373, 1.94596),  # 10
    (33.4058, 8.395, None),
    (0.0, 0.223, None),
    (2.7649, 0.233, 1.58313),
    (27.5363, 1.641, None),
    (-35.1305, 0.385, 1.7433),  # 15
    (-1.2655, 0.074, 1.64769),
    (-7.4522, 0.279, None),
    (13.1023, 0.093, 1.883),
    (2.7925, 0.279, None),
    (2.8183, 0.506, 1.8042),  # 20
    (-2.7342, 0.093, 1.90366),
    (-41.2661, 2.196, None),
    (0.0, 0.388, 1.5168),
    (0.0, 0.151077, None),  # 24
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
