"""Projection lens, 5 elements, 1 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (0.0, -0.22239, 0.052049, -0.97017, 2.0111, -0.055325, -3.3712, 3.5119, -1.2326, 0.02968, 0.017219, 0.0085358, 0.0038754),
    2: (-1.0, -0.21338, -0.065894, 0.26213, -0.8546, 1.9747, 1.8734, -7.4734, 5.2073, -0.32452, -0.19488, -0.10328, -0.050593),
    10: (0.0, 0.0, -0.44542, 0.081728, -0.56982, -0.2679, -0.11405, -0.11762, -0.12791, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, -0.31779, 0.18907, -0.60108, -0.096248, 0.0989, 0.098198, 0.070869, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.493, 0.15, 1.491),  # 1
    (0.575, 2.1, None),
    (0.0, 0.51, None),
    (1.846, 0.35, 1.8),
    (-8.889, 0.92, None),  # 5
    (-1.138, 0.06, 1.8052),
    (1.827, 0.0, None),
    (1.714, 0.36, 1.713),
    (-1.158, 0.01, None),
    (15.59, 0.3, 1.491),  # 10
    (-1.949, 0.51, None),
    (0.0, 1.54, 1.5163),
    (0.0, -0.004890121, None),  # 13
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
