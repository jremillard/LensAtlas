"""Video camera zoom lens, 11 elements, 4.28 to 49.36 mm, f/1.66 to 2.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d10, d12, d17, d19
    1: (0.5, 19.64, 4.8, 6.21, 2.009198),
    2: (10.75, 9.39, 2.47, 8.54, 2.003599),
    3: (16.82, 3.32, 6.77, 4.24, 1.958232),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (5.7665, -1.0611e-05, 2.1119e-07, -1.547e-09, 4.6512e-12, -1.9611e-15),
    3: (26.097, -1.5791e-06, 2.945e-07, -2.668e-09, 9.004e-12, -7.4934e-15),
    8: (-1.0424, 0.00071329, -5.5208e-05, 2.1638e-06, 0.0, 0.0),
    10: (-0.024422, 0.00016612, -1.596e-05, -9.4443e-07, 7.0751e-08, 0.0),
    13: (0.026494, 2.8529e-05, -3.1901e-06, -7.9123e-08, 2.1768e-09, 0.0),
    15: (2.031, 0.00016343, -1.4039e-05, 9.9192e-10, -1.2895e-08, 0.0),
}  # fmt: skip


def rows(d5, d10, d12, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (48.744, 7.1, 1.497),  # 1
        (-24.682, 2.0, 1.583),
        (67.371, 0.2, None),
        (20.579, 4.5, 1.6968),
        (-107.073, d5, None),  # 5
        (0.0, 0.55, 1.72916),
        (4.571, 2.75, None),
        (-8.232, 1.54, 1.497),
        (7.771, 2.47, 1.583),
        (-22.535, d10, None),  # 10
        (21.663, 1.73, 1.48749),
        (-61.979, d12, None),
        (9.268, 4.0, 1.497),
        (-16.346, 1.9, 1.583),
        (9.435, 0.46, None),  # 15
        (11.563, 4.2, 1.48749),
        (-11.563, d17, None),
        (0.0, 4.3, 1.51633),
        (0.0, d19, None),  # 19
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
