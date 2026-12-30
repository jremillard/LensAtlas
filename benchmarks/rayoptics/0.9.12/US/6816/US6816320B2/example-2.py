"""Zoom projection lens, 19.2 to 22.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.96  # no value depends on it

POSITIONS = {  # d7, d9, d11, d16
    1: (2.06, 10.63, 25.65, 0.55),
    2: (1.95, 0.55, 28.92, 7.47),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.6245, 1.563e-06, -4.654e-08, 3.006e-10, -1.062e-12, 1.378e-15),
}  # fmt: skip


def rows(d7, d9, d11, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (46.383, 1.65, 1.705),  # 1
        (19.914, 0.05, 1.526),
        (17.00102, 12.21, None),
        (-46.696, 1.5, 1.605),
        (59.0, 3.15, None),  # 5
        (-117.243, 2.63, 1.839),
        (-64.042, d7, None),
        (69.656, 3.95, 1.839),
        (-223.405, d9, None),
        (37.955, 3.86, 1.776),  # 10
        (6991.75, d11, None),
        (-21.065, 1.25, 1.854),
        (39.72, 8.95, 1.489),
        (-22.356, 0.2, None),
        (339.726, 4.07, 1.661),  # 15
        (-42.429, d16, None),
        (42.559, 4.61, 1.727),
        (-201.557, 5.0, None),
        (0.0, 29.2, 1.518),
        (0.0, 4.542154, None),  # 20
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
