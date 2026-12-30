"""Zoom lens, 4 elements, 7.493 to 12.488 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.37  # no value depends on it

POSITIONS = {  # d3, d4, d6, d8
    1: (0.1, 2.7, 2.26, 0.75),
    2: (2.91, 7.04, 0.75, 0.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (2.604, 0.001677, 0.000302, 4.8e-05, -3e-06),
    6: (-4.974, 0.002898, 0.000591, 9.3e-05, -5e-06),
}  # fmt: skip


def rows(d3, d4, d6, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (8.176, 1.94, 1.517),  # 1
        (-5.919, 0.59, 1.62),
        (-39.92, d3, None),
        (0.0, d4, None),
        (6.244, 2.02, 1.53),  # 5
        (-6.387, d6, None),
        (-4.193, 1.0, 1.847),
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
