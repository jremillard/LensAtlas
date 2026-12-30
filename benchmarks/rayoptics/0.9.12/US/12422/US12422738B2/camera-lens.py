"""Camera lens, 11 elements, 1.42 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.071  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    5: (0.0, -4.1122927e-17, 0.18552331, -0.31067278, 0.40347351, -0.22465502, -0.2922905, 0.42544849, 0.079157097, -0.3758914, 0.075064048, 0.17764984, -0.070498683, -0.046612856, 0.024442851, 0.006397838, -0.0039704749, -0.00035837484, 0.00025111309),
    6: (0.0, 7.8133561e-16, 0.22184976, -0.48495901, 0.57507169, -0.089170876, -0.58340606, 0.21751768, 0.47938719, -0.23986054, -0.22644574, 0.12283037, 0.066409872, -0.033505133, -0.012804657, 0.004710739, 0.0016102872, -0.00026910045, -0.0001005547),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.254, 0.17, 1.95375),  # 1
    (2.261, 0.46, None),
    (3.219, 0.21, 1.91083),
    (1.842, 0.55, None),
    (4.864, 0.27, 1.58135),  # 5
    (1.609, 0.69, None),
    (0.0, 0.62, 1.48749),
    (2.354, 0.24, None),
    (3.731, 0.91, 1.60342),
    (-19.501, 0.03, None),  # 10
    (4.881, 1.13, 1.62005),
    (-3.763, 1.1, None),
    (0.0, 0.69, None),
    (-7.201, 0.51, 1.95375),
    (2.844, 0.74, 1.53775),  # 15
    (-2.844, 0.03, None),
    (10.538, 0.92, 1.53775),
    (-1.984, 0.32, 1.91083),
    (-4.095, 0.03, None),
    (8.543, 1.14, 1.48749),  # 20
    (-3.805, 1.71, None),
    (0.0, 0.17, 1.5168),
    (0.0, 1.513547, None),  # 23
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
