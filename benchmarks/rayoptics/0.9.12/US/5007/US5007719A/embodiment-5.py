"""Zoom lens, 11 elements, 18.577 to 28.763 mm, f/3.45 to 5.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.93  # no value depends on it

POSITIONS = {  # d7, d9, d13, d22
    1: (0.566, 0.5, 4.374, 3.496304),
    2: (0.507, 4.433, 0.5, 3.502952),
}

ASPHERES = {  # surface: K, A4, A6
    8: (0.0, 1.1857e-05, 2.5e-07),
}  # fmt: skip


def rows(d7, d9, d13, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3, None),  # 1
        (0.0, 1.0, 1.51633),
        (0.0, 3.5, None),
        (0.0, 1.0, 1.51633),
        (0.0, 3.2, None),  # 5
        (0.0, 1.0, 1.79952),
        (0.0, d7, None),
        (11.8473, 3.9754, 1.51633),
        (31.4715, d9, None),
        (0.0, 6.9537, 1.54869),  # 10
        (0.0, 1.2, None),
        (-15.8268, 0.8, 1.883),
        (19.5676, d13, None),
        (0.0, 2.827, 1.72916),
        (-14.559, 0.2, None),  # 15
        (40.627, 2.5, 1.72916),
        (-70.113, 0.2, None),
        (9.56, 2.9503, 1.72916),
        (38.3084, 0.97, 1.84666),
        (11.3011, 1.87, None),  # 20
        (0.0, 10.5, 1.54869),
        (0.0, d22, None),  # 22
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
print(json.dumps(out))
