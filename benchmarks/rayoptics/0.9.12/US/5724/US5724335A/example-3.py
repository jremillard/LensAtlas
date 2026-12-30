"""Disc lens for two disc thicknesses, f 3.36 mm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

POSITIONS = {  # d2, d3
    1: (1.53, 0.6),
    2: (1.351, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.89452, 0.0063906, 0.00031609, 1.7649e-05, -1.5894e-05),
    2: (-20.325, 0.01989, -0.011189, 0.0026971, -0.00026492),
}  # fmt: skip


def rows(d2, d3):
    """Surfaces 1 to 4: radius (0 is flat), thickness, index."""
    return [
        (2.08, 2.7, 1.4981),  # 1
        (-4.875, d2, None),
        (0.0, d3, 1.58),
        (0.0, 0.0, None),  # 4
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
