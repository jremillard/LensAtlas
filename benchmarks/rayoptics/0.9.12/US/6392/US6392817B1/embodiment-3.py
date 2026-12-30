"""Zoom lens, 13 elements, 1 to 2.84 mm, f/2.88 to 2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d18, d22
    1: (0.13, 1.19, 0.5, 0.81, 0.3563357),
    2: (0.72, 0.6, 0.35, 0.95, 0.3590425),
    3: (1.11, 0.2, 0.39, 0.91, 0.3604327),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (-14.2973, -0.0632396, 0.228644, -3.08094, 32.9424, -100.656),
    17: (-23.6804, -0.00772564, 0.010765, -0.00896955, -0.155468, 0.421895),
}  # fmt: skip


def rows(d5, d10, d13, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (4.887, 0.16, 1.84666),  # 1
        (2.457, 0.83, 1.48749),
        (-27.998, 0.03, None),
        (2.132, 0.53, 1.772499),
        (8.454, d5, None),  # 5
        (15.623, 0.09, 1.834807),
        (0.683, 0.34, None),
        (-5.683, 0.08, 1.517417),
        (0.745, 0.39, 1.84666),
        (2.61, d10, None),  # 10
        (1.975, 0.23, 1.58313),
        (-2.22, 0.14, None),
        (0.0, d13, None),
        (-2.373, 0.08, 1.84666),
        (1.647, 0.34, 1.696797),  # 15
        (-1.995, 0.03, None),
        (4.685, 0.29, 1.6935),
        (-2.134, d18, None),
        (0.0, 0.19, 1.5168),
        (0.0, 0.2, 1.55232),  # 20
        (0.0, 0.12, 1.55671),
        (0.0, d22, None),  # 22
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
