"""Zoom lens, 8 elements, 5.6 to 16.8 mm, f/2.8 to 4.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (12.4258, 3.0, 3.0558),
    2: (6.9489, 4.1809, 7.3519),
    3: (2.0, 7.2377, 9.2439),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00043597, -1.6456e-06, 1.0643e-08),
    3: (0.0, -0.00026427, -1.8889e-07, 1.8385e-07),
    6: (0.0, -0.00076973, -3.9503e-07, -3.2204e-07),
    16: (0.0, 0.00072127, -1.1524e-05, 1.7886e-07),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-13.97, 8.3, 1.5091),  # 1
        (0.0, 0.9, None),
        (-7.37, 2.0, 1.4875),
        (49.37, d4, None),
        (0.0, 0.0, None),  # 5
        (38.07, 1.68, 1.4875),
        (-9.39, 2.25, None),
        (20.5, 2.39, 1.4875),
        (-8.65, 0.1, None),
        (-19.81, 1.83, 1.4875),  # 10
        (-6.7, 1.1, 1.7234),
        (-11.2, d12, None),
        (-242.43, 1.3, 1.7552),
        (4.89, d14, None),
        (14.89, 2.3, 1.5182),  # 15
        (-8.1, 0.58, None),
        (0.0, 1.2, 1.5163),
        (0.0, 1.34, 1.5477),
        (0.0, 0.3, None),
        (0.0, 0.75, 1.5163),  # 20
        (0.0, 1.19, None),  # 21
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
