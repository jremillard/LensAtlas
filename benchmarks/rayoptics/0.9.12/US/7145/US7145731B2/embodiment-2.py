"""Zoom lens, 4 elements, 7.333 to 14.014 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.37  # no value depends on it

POSITIONS = {  # d3, d4, d6, d8
    1: (0.2, 0.75, 4.12, 0.8),
    2: (1.43, 7.01, 0.52, 0.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.021025, 0.011641, -0.00769, -0.00089),
    6: (-10.0, -0.059387, 0.01753, -0.003618, -0.000233),
}  # fmt: skip


def rows(d3, d4, d6, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (6.76, 1.65, 1.713),  # 1
        (-10.797, 0.6, 1.805),
        (35.208, d3, None),
        (0.0, d4, None),
        (-4.789, 1.9, 1.53),  # 5
        (-2.557, d6, None),
        (-6.451, 1.0, 1.847),
        (0.0, d8, None),  # 8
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
print(json.dumps(out))
