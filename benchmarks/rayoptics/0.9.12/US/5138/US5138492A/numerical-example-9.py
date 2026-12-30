"""Video lens, 10 elements, 1 to 5.7 mm, f/1.8 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19
    1: (0.15, 1.87, 0.83, 0.553518),
    2: (1.3, 0.72, 0.35, 1.037788),
    3: (1.79, 0.23, 0.83, 0.5474047),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.052154, 0.0017118, -0.014258),
    17: (0.0, -0.015148, 0.034412, -0.18104),
}  # fmt: skip


def rows(d5, d10, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (9.8982, 0.1405, 1.80518),  # 1
        (2.8504, 0.5785, 1.60311),
        (-11.1889, 0.0331, None),
        (2.3667, 0.3554, 1.804),
        (7.1765, d5, None),  # 5
        (11.918, 0.0826, 1.883),
        (0.8058, 0.3705, None),
        (-1.2237, 0.0826, 1.51742),
        (1.2237, 0.281, 1.84666),
        (-173.157, d10, None),  # 10
        (0.0, 0.2, None),
        (1.6567, 0.4793, 1.58313),
        (-9.0234, d13, None),
        (2.5048, 0.0826, 1.84666),
        (1.0645, 0.0462, None),  # 15
        (1.2669, 0.6198, 1.58313),
        (-2.1958, 0.8264, None),
        (0.0, 1.0744, 1.51633),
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
