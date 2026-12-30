"""Wide-angle lens with rear focus, 5 elements, 17.8 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.86  # no value depends on it

POSITIONS = {  # object distance, d5, d12
    1: (1e10, 4.999, 22.91),
    2: (99.71, 1.914, 25.99),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.773e-05, -3.44e-07, 1.196e-09),
    2: (0.0, -1.006e-05, -5.587e-07, -3.946e-09),
    9: (0.0, -3.905e-05, 6.491e-08, 0.0),
    10: (0.0, 3.419e-05, 2.932e-08, 5.83e-10),
}  # fmt: skip


def rows(d5, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (73.227, 1.8, 1.80466),  # 1
        (11.186, 7.394, None),
        (22.1, 5.7, 1.883),
        (-66.502, 8.991, None),
        (0.0, d5, None),  # 5
        (-10.451, 1.5, 1.71736),
        (74.162, 3.6, 1.72916),
        (-15.646, 0.1, None),
        (53.258, 4.3, 1.497),
        (-15.544, 0.0, None),  # 10
        (0.0, 2.45, 1.51633),
        (0.0, d12, None),  # 12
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m"] = magnification(lens)
print(json.dumps(out))
