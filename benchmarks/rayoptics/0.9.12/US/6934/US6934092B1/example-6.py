"""Zoom lens, 7 elements, 1 to 2.97 mm, f/2.85 to 5.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d9, d13, d15
    1: (2.72, 1.66, 0.53, 0.5266594),
    2: (0.54, 0.5, 1.6, 0.5262777),
    3: (0.43, 0.29, 1.91, 0.5200551),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.382272, -0.0551425, -0.0271024, -0.0656724, 0.0465365),
    13: (4.61127, 0.0979659, 0.247713, -0.37365, -0.728627),
}  # fmt: skip


def rows(d8, d9, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (28.187, 0.4, 1.84666),  # 1
        (-26.411, 0.05, None),
        (4.823, 0.27, 1.772499),
        (1.788, 0.31, None),
        (3.037, 0.21, 1.693501),  # 5
        (1.324, 0.63, None),
        (1.532, 0.4, 1.698947),
        (1.934, d8, None),
        (0.0, d9, None),
        (1.124, 0.69, 1.583126),  # 10
        (-2.052, 0.04, None),
        (-32.29, 0.72, 1.805181),
        (1.742, d13, None),
        (0.0, 0.82, 1.51633),
        (0.0, d15, None),  # 15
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
