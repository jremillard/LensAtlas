"""Zoom lens, 6 elements, 31.99 to 74 mm, f/4 to 9.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (11.69, 6.521702),
    2: (5.03, 25.107363),
    3: (1.75, 46.271966),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.0001323, 7.779e-07, 2.058e-08, 0.0),
    9: (0.0, -1.096e-06, 5.505e-07, -1.631e-09, -1.494e-11),
    10: (0.0, -3.377e-05, 1.094e-07, 1.079e-09, -2.895e-11),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (14.52, 1.5, 1.531717),  # 1
        (17.29, 0.81, None),
        (-103.08, 1.06, 1.658296),
        (187.54, 4.24, None),
        (63.04, 1.12, 1.846659),  # 5
        (21.09, 0.99, None),
        (25.14, 2.97, 1.571351),
        (-12.23, d8, None),
        (-34.61, 2.87, 1.6727),
        (-24.63, 5.42, None),  # 10
        (-11.41, 1.5, 1.712995),
        (-78.31, d12, None),  # 12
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
