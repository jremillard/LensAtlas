"""Infrared zoom lens, 4 elements, 35.01 to 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 10600.0  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6, d8, d10
    1: (12.5, 63.036, 51.58, 8.819, 18.0),
    2: (65.536, 10.0, 54.574, 5.8248, 18.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (17.5449, -3.13306e-08, -2.42866e-12, 0.0),
    3: (-100.0013, 6.13608e-07, -1.92476e-09, 1.30313e-12),
    4: (82.4977, 1.26877e-06, -2.48226e-09, 1.49943e-12),
    5: (-2.1716, 1.61863e-07, 6.75443e-10, -9.52129e-13),
    6: (5.2011, -1.52912e-06, 6.19667e-10, -1.65398e-12),
    8: (0.2358, 1.03673e-07, 2.58085e-10, 0.0),
}  # fmt: skip


def rows(d2, d4, d6, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (217.4855, 9.0, 4.0032),  # 1
        (418.5663, d2, None),
        (-240.7084, 4.5, 4.0032),
        (430.2428, d4, None),
        (67.8117, 7.0, 4.0032),  # 5
        (92.1746, d6, None),
        (37.8153, 5.0, 4.0032),
        (44.8231, d8, None),
        (0.0, 1.0, 4.0032),
        (0.0, d10, None),  # 10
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
