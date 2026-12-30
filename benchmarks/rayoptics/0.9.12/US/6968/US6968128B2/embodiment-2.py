"""Zoom lens, 7 elements, 4.65 to 8.86 mm, f/2.88 to 4.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15
    1: (7.4, 1.89, 2.76, 1.307567),
    2: (3.81, 1.78, 5.74, 1.31504),
    3: (2.11, 1.98, 8.41, 1.315488),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.62957, 0.00523543, -4.56125e-05, 8.70345e-07, 1.10972e-07),
    6: (0.426982, -0.00165814, -0.00013017, -1.60072e-05, 5.41461e-07),
    9: (0.0, 0.00312173, 0.000255268, -6.6747e-05, 1.70497e-05),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (17.41, 1.2, 1.74013),  # 1
        (2.907, 1.81, None),
        (5.519, 1.6, 1.84666),
        (9.477, d4, None),
        (0.0, 0.59, None),  # 5
        (4.065, 2.0, 1.68707),
        (-13.092, 0.2, None),
        (48.205, 0.7, 1.83243),
        (4.471, d9, None),
        (43.811, 1.5, 1.48749),  # 10
        (-12.023, d11, None),
        (13.248, 1.5, 1.696797),
        (-446.589, 1.0, None),
        (0.0, 2.61, 1.51633),
        (0.0, d15, None),  # 15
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
