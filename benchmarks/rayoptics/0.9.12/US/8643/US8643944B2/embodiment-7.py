"""Infrared zoom lens, 5 elements, 14.04 to 39.96 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 10600.0  # nm
STOP = 7
EPD = 0.7  # no value depends on it

POSITIONS = {  # d2, d6, d8, d10, d12
    1: (14.025, 25.89, 16.229, 1.563, 17.995),
    2: (27.906, 12.009, 14.603, 3.189, 17.995),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-30.6441, 8.85008e-07, -2.369e-10),
    7: (-16.1838, 1.09487e-05, -2.76752e-07),
    8: (7.9385, -2.4108e-05, -2.09727e-07),
    10: (81.6428, 1.18066e-06, -1.06211e-08),
}  # fmt: skip


def rows(d2, d6, d8, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (81.0, 5.0, 4.0032),  # 1
        (161.1561, d2, None),
        (-110.0, 1.0, 4.0032),
        (81.7103, 1.315, None),
        (-59.6537, 1.0, 4.0032),  # 5
        (-97.6426, d6, None),
        (40.7897, 3.0, 4.0032),
        (63.2175, d8, None),
        (49.0, 3.0, 4.0032),
        (141.9859, d10, None),  # 10
        (0.0, 1.0, 4.0032),
        (0.0, d12, None),  # 12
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
