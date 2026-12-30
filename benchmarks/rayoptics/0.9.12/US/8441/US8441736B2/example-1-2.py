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
    1: (0.0, -0.1775, -0.05304, -0.94883, 2.0753, -0.061589, -3.4207, 3.5552, -1.2508, 0.031349, 0.018511, 0.0093023, 0.0042719),
    2: (-1.0, -0.17977, -0.13226, 0.045679, -0.65947, 1.9822, 1.8447, -7.5943, 5.2847, -0.3244, -0.19335, -0.10214, -0.050006),
    10: (0.0, 0.0, -0.063801, -0.04761, 0.071195, -0.023106, -0.035377, -0.0015617, 0.013692, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, 0.051114, 0.043203, -0.081379, 0.012553, 0.032207, -0.0018315, -0.014982, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.685, 0.15, 1.491),  # 1
    (0.593, 1.84, None),
    (0.0, 0.33, None),
    (1.923, 0.28, 1.7859),
    (-13.003, 1.36, None),  # 5
    (-0.99, 0.06, 1.8052),
    (3.277, 0.04, None),
    (8.589, 0.42, 1.713),
    (-1.301, 0.08, None),
    (1.627, 0.67, 1.4875),  # 10
    (-1.473, 0.44, None),
    (0.0, 1.54, 1.5163),
    (0.0, -0.009799, None),  # 13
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
