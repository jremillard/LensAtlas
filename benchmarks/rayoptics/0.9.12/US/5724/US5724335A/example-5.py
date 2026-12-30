"""Disc lens for two disc thicknesses, f 3.36 mm, NA 0.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.17  # no value depends on it

POSITIONS = {  # d3, d4
    1: (1.567, 0.6),
    2: (1.376, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.5975, 0.0052539, -0.0019548, 0.00057659, -6.3282e-05),
    2: (-63.575, -0.013166, 0.010593, -0.0034601, 0.00039428),
}  # fmt: skip


def rows(d3, d4):
    """Surfaces 1 to 5: radius (0 is flat), thickness, index."""
    return [
        (2.13, 2.6, 1.4981),  # 1
        (-4.644, 0.05, None),
        (0.0, d3, None),
        (0.0, d4, 1.58),
        (0.0, 0.0, None),  # 5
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
out["f"] = focal_length(lens)
print(json.dumps(out))
