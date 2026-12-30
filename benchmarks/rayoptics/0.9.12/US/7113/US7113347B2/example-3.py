"""Zoom lens, 7 elements, 1 to 2 mm, f/2.49 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (2.12, 0.79, 0.59, 0.299815),
    2: (0.84, 1.45, 0.57, 0.299718),
    3: (0.41, 2.35, 0.32, 0.291898),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.114032, 0.0267387, -0.323821, 0.420448, -0.339683),
    6: (0.0, -0.0307051, 0.0268063, 0.0, 0.0, 0.0),
    13: (0.0, -0.0275565, 0.156521, -0.560681, 1.06327, -0.773626),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (15.872, 0.21, 1.6747),  # 1
        (0.984, 0.51, None),
        (2.011, 0.25, 1.84666),
        (3.882, d4, None),
        (0.0, 0.0, None),  # 5
        (1.049, 0.38, 1.6935),
        (-18.496, 0.06, None),
        (-1.875, 0.14, 1.522494),
        (1.019, 0.1, None),
        (7.075, 0.08, 1.805181),  # 10
        (0.879, 0.35, 1.772499),
        (-1.696, d12, None),
        (2.412, 0.25, 1.58313),
        (-39.003, d14, None),
        (0.0, 0.43, 1.54427),  # 15
        (0.0, d16, None),  # 16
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
