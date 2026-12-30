"""Zoom lens, 8 elements, 36.2 to 102.6 mm, f/4.5 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d17
    1: (43.72, 8.7, 53.007633),
    2: (17.82, 5.88, 71.73584),
    3: (2.0, 3.3, 103.699895),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 2.2929e-05, 5.8241e-08, 1.0216e-10, 1.6065e-12),
}  # fmt: skip


def rows(d6, d12, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (59.248, 2.0, 1.7432),  # 1
        (38.191, 5.32, None),
        (297.036, 1.8, 1.713),
        (29.663, 3.88, None),
        (29.451, 3.71, 1.80518),  # 5
        (44.697, d6, None),
        (27.6, 2.77, 1.6968),
        (81.374, 0.1, None),
        (25.33, 2.92, 1.6583),
        (77.593, 0.98, None),  # 10
        (-250.083, 1.0, 1.76182),
        (40.015, d12, None),
        (0.0, 1.0, None),
        (55.054, 3.01, 1.6935),
        (-63.78, 0.1, None),  # 15
        (143.141, 1.93, 1.62012),
        (34.384, d17, None),  # 17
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
