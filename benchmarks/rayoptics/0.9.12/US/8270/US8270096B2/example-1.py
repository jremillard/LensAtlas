"""Zoom lens, 5 elements, 4.2 to 15.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.21  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (12.428, 3.3613, 1.9525),
    2: (0.6815, 14.3095, 1.439),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (1.891247, -0.000550292627, -3.90081893e-05, 2.22517662e-06, -3.29480912e-08, -8.88537388e-11, 1.18244619e-10, -5.75716349e-12),
    4: (1.371508, -0.000779519566, -3.17852908e-05, 2.57527394e-06, -1.09806363e-07, 6.05255361e-09, -1.85306142e-10, -6.48843465e-13),
    5: (-3.38292, 0.00761616608, -0.000501392006, -4.92792716e-05, 4.20706002e-05, -1.02950127e-05, 1.42880302e-06, -1.01939687e-07),
    6: (-147.4572, 0.000179622017, 0.000594625391, -0.000600809753, 0.000290545574, -7.2952915e-05, 9.23481619e-06, -4.81524134e-07),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (114.4, 0.7, 1.7725),  # 1
        (5.52, 1.613, None),
        (10.86, 1.32, 1.8466),
        (22.199, d4, None),
        (3.54, 1.1417, 1.7433),  # 5
        (-29.0738, 0.066, None),
        (5.51, 0.989, 1.9228),
        (2.42, 0.558, None),
        (0.0, d9, None),
        (23.815, 1.3667, 1.6967),  # 10
        (-14.8019, d11, None),
        (0.0, 0.3, 1.5168),
        (0.0, 0.3, None),
        (0.0, 0.5, 1.5168),
        (0.0, 0.4, None),  # 15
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
