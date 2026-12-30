"""Lens with several focus positions, 11 elements, 36 to 36.94 mm, f/3.6 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12, d20
    1: (1e10, 11.274, 57.8002),
    2: (1434.993, 10.321, 58.75329),
    3: (177.0548, 3.464, 65.60998),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, 3.06e-06, 2.868e-09, -1.268e-11, 4.817e-16),
    20: (0.0, 7.658e-06, 9.964e-09, 2.314e-11, 0.0),
}  # fmt: skip


def rows(d12, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (53.064, 2.2, 1.7725),  # 1
        (23.194, 10.016, None),
        (59.563, 2.0, 1.72916),
        (24.124, 0.4, 1.527),
        (20.3, 12.107, None),  # 5
        (53.743, 5.485, 1.7552),
        (-1193.312, 2.137, None),
        (-192.777, 11.0, 1.51742),
        (-24.211, 2.0, 1.804),
        (-760.091, 0.165, None),  # 10
        (-440.523, 8.739, 1.51823),
        (-29.12, d12, None),
        (35.438, 5.24, 1.48749),
        (-61.231, 1.5, 1.84666),
        (-132.245, 9.424, None),  # 15
        (0.0, 12.318, None),
        (97.265, 1.492, 1.84666),
        (47.378, 0.949, None),
        (182.535, 2.752, 1.58636),
        (-97.141, d20, None),  # 20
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
