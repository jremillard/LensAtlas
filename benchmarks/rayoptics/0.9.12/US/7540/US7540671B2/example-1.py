"""Zoom lens, 5 elements, 4.4 to 8.78 mm, f/2.8 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (3.16, 4.24, 0.732247),
    2: (1.38, 5.47, 0.717364),
    3: (0.14, 7.26, 0.610084),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (298.089, -0.0132975, 0.00240059, -0.000112956, 0.0),
    2: (-6.673, 0.00726462, -0.0026728, 0.00115842, -0.000124655),
    6: (-1.68, 0.00359073, -0.000937097, 0.000154936, -3.54681e-05),
    10: (1.84, 0.00669764, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-41.781, 0.6, 1.8061),  # 1
        (3.177, 0.66, None),
        (6.332, 0.62, 1.84666),
        (24.596, d4, None),
        (0.0, 0.1, None),  # 5
        (2.662, 0.95, 1.51633),
        (-6.827, 0.1, None),
        (9.099, 0.86, 1.8061),
        (-2.887, 0.61, 1.68893),
        (3.039, d10, None),  # 10
        (0.0, 0.5, 1.51633),
        (0.0, d12, None),  # 12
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
