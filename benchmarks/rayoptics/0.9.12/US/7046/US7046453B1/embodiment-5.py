"""Zoom lens, 6 elements, 4.898 to 8.728 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.24  # no value depends on it

POSITIONS = {  # d2, d10, d14
    1: (5.24, 1.927, 0.5),
    2: (2.568, 4.599, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.541916, -0.000217713, -0.000146712, 6.92152e-06, 4.36252e-07),
    2: (0.062104, 0.00117334, -0.000175252, -6.45287e-05, 1.36159e-05),
    9: (-5.002061, -0.0343674, -0.00812569, -0.00139806, -0.00015173),
    10: (-4.167022, -0.00350275, -0.0058933, -0.000121543, 0.000407579),
}  # fmt: skip


def rows(d2, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (52.114, 0.6, 1.543),  # 1
        (3.708, d2, None),
        (2.925, 1.117, 1.804),
        (-11.208, 0.558, None),
        (-4.977, 0.572, 1.805),  # 5
        (4.84, 0.145, None),
        (2.85, 1.115, 1.517),
        (10.275, 0.2, None),
        (3.938, 0.798, 1.52),
        (2.864, d10, None),  # 10
        (-26.937, 1.33, 1.713),
        (-7.622, 0.597, None),
        (0.0, 0.3, 1.517),
        (0.0, d14, None),  # 14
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
