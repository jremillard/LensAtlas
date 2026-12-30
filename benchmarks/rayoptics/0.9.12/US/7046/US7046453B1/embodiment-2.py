"""Zoom lens, 6 elements, 5.056 to 8.932 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.25  # no value depends on it

POSITIONS = {  # d2, d9, d13
    1: (5.639, 2.44, 0.5),
    2: (2.759, 5.32, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (8.998414, -0.00430239, 8.52077e-05, 2.06663e-05, -2.36851e-07),
    2: (-7.018141, 0.00844452, -0.00132563, 8.41895e-05, 1.47235e-05),
    5: (3.549282, 0.0120077, -0.0127473, 0.0135419, -0.00508264),
    8: (-0.668731, -0.031321, -0.0224909, -0.00504784, 0.00264617),
    9: (2.530066, -0.00620857, -0.0437533, 0.0203316, -0.00847188),
}  # fmt: skip


def rows(d2, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (19.995, 0.6, 1.543),  # 1
        (3.857, d2, None),
        (2.499, 1.135, 1.803),
        (-9.978, 0.04, 1.52),
        (-9.978, 0.466, None),  # 5
        (-6.501, 0.6, 1.847),
        (3.008, 0.193, None),
        (2.456, 0.72, 1.525),
        (2.918, d9, None),
        (11.742, 1.67, 1.713),  # 10
        (-11.742, 0.698, None),
        (0.0, 0.3, 1.517),
        (0.0, d13, None),  # 13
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
