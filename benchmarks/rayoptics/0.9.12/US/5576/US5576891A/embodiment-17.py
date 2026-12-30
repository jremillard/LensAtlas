"""Zoom lens, 7 elements, 39.111 to 101.625 mm, f/4.6 to 9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (16.62, 7.470839),
    2: (7.9, 32.371216),
    3: (2.5, 72.437585),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-2.31778, 1.06903e-05, 6.20699e-08, 4.9744e-09, -2.49701e-11),
    11: (0.10626, -4.09542e-06, 7.25357e-08, -1.11384e-09, 4.30934e-12),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (17.434, 1.93, 1.62004),  # 1
        (29.812, 1.48, None),
        (-16.482, 1.5, 1.883),
        (34.436, 0.08, None),
        (33.546, 4.55, 1.58913),  # 5
        (-20.634, 0.1, None),
        (48.596, 3.69, 1.48749),
        (-15.531, 0.5, None),
        (0.0, d9, None),
        (-44.818, 3.32, 1.7859),  # 10
        (-20.513, 2.96, None),
        (-16.172, 1.5, 1.713),
        (-236.177, 3.22, None),
        (-19.693, 1.5, 1.48749),
        (-49.421, d15, None),  # 15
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
