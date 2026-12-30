"""Zoom lens, 13 elements, 4.76 to 97.62 mm, f/1.67 to 3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d14, d19, d25
    1: (0.85, 26.89, 7.04, 9.72),
    2: (26.36, 1.38, 13.72, 3.04),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (0.2009596, -0.0027107783, 0.00039159691, 1.5512455e-05, -2.2619776e-06, -1.0179475e-06, -2.3654085e-07, -1.9141701e-09, 2.1744553e-08),
    14: (0.1134285, -0.0027685411, 0.00010806443, 9.3411521e-06, -1.4593893e-06, -9.9908776e-07, -3.2655453e-07, -4.3774085e-08, 2.7628432e-08),
    16: (0.0851113, -0.00025129274, 1.5787769e-05, 1.7228167e-05, -2.6507071e-06, -6.9638706e-07, 1.5772678e-08, 2.4457934e-08, -2.4367567e-09),
    17: (0.0317813, -0.00034678133, 0.0002079935, -2.0626917e-06, -1.7027907e-06, -5.2190254e-07, -5.6788608e-08, 3.4739103e-08, -2.8254207e-09),
}  # fmt: skip


def rows(d7, d14, d19, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (59.8388, 1.3, 1.84666),  # 1
        (31.4544, 5.61, 1.497),
        (292.1642, 0.1, None),
        (33.683, 3.7, 1.713),
        (92.9498, 0.1, None),  # 5
        (33.7803, 3.05, 1.72916),
        (65.5387, d7, None),
        (57.4195, 0.6, 1.90366),
        (5.6798, 3.2, None),
        (-23.7477, 0.6, 1.883),  # 10
        (9.0107, 3.41, 1.8081),
        (-16.951, 0.1, None),
        (55.2091, 0.9, 1.50957),
        (29.0562, d14, None),
        (0.0, 1.4, None),  # 15
        (9.9395, 3.2, 1.80348),
        (38.8896, 0.22, None),
        (10.1342, 0.6, 1.94595),
        (7.0396, d19, None),
        (26.0411, 3.2, 1.48749),  # 20
        (-12.2766, 0.3, None),
        (-9.8181, 0.55, 1.84666),
        (-22.142, 0.1, None),
        (226.5453, 1.95, 1.62299),
        (-13.6112, d25, None),  # 25
        (0.0, 1.61, 1.5168),
        (0.0, 1.36, None),
        (0.0, 0.32, 1.5168),
        (0.0, 1.0, None),  # 29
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
