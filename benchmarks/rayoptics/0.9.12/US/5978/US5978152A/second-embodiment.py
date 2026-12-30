"""Zoom lens, 10 elements, 4.886 to 44.946 mm, f/1.49 to 2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d20
    1: (0.7, 13.389, 6.099, 1.0, 2.119084),
    2: (9.807, 4.276, 1.501, 5.598, 2.108318),
    3: (12.45, 1.633, 4.968, 2.132, 2.121456),
}

ASPHERES = {  # surface: K, A4, A6
    8: (-1.46313, -0.000671083, -2.14482e-05),
    11: (-0.754703, -0.000178353, 9.08433e-08),
    12: (-6.04953, 2.71911e-06, 8.94155e-08),
    17: (0.292653, -0.000224651, -9.28589e-06),
}  # fmt: skip


def rows(d5, d10, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (48.298, 0.9, 1.80518),  # 1
        (17.769, 4.53, 1.60311),
        (-67.792, 0.2, None),
        (14.615, 2.67, 1.6968),
        (42.519, d5, None),  # 5
        (42.519, 0.6, 1.7725),
        (4.84, 2.15, None),
        (-6.475, 0.8, 1.66547),
        (5.884, 1.8, 1.80518),
        (-317.238, d10, None),  # 10
        (7.718, 4.6, 1.66547),
        (-12.767, 0.1, None),
        (15.123, 2.4, 1.51633),
        (-37.47, 0.1, None),
        (-47.282, 0.6, 1.84666),  # 15
        (6.34, d16, None),
        (8.043, 2.5, 1.5145),
        (-25.947, d18, None),
        (0.0, 4.0, 1.51633),
        (0.0, d20, None),  # 20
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
out["fw_f1"] = None  # this program cannot calculate it
out["fw_f2"] = None  # this program cannot calculate it
out["fw_f3"] = None  # this program cannot calculate it
out["fw_f4"] = None  # this program cannot calculate it
print(json.dumps(out))
