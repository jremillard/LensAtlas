"""Zoom lens, 7 elements, 29 to 78 mm, f/4.1 to 10.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (7.68, 8.215658),
    2: (3.85, 25.567686),
    3: (1.96, 48.56245),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 0.00021331, 1.6587e-06, 6.6966e-08),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (17.733, 1.7, 1.54475),  # 1
        (93.173, 0.99, None),
        (-10.251, 1.0, 1.84999),
        (-87.853, 0.9, None),
        (2055.322, 2.53, 1.5),  # 5
        (-9.755, 0.1, None),
        (35.305, 2.91, 1.59773),
        (-7.262, 1.2, 1.83999),
        (-14.482, 1.0, None),
        (0.0, d10, None),  # 10
        (-22.608, 1.92, 1.58547),
        (-14.399, 3.04, None),
        (-6.9, 1.5, 1.804),
        (-27.829, d14, None),  # 14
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
