"""Wide-angle lens with rear focus, 6 elements, 14.23 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.69  # no value depends on it

POSITIONS = {  # object distance, d7, d14
    1: (1e10, 5.001, 19.47),
    2: (100.15, 2.992, 21.48),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 3.668e-05, -9.182e-08, 3.717e-10),
    2: (0.0, -4.595e-05, -1.589e-07, -9.646e-11),
    3: (0.0, -6.507e-05, 0.0, 0.0),
    11: (0.0, -7.38e-05, -1.45e-08, 0.0),
    12: (0.0, 5.82e-05, -6.426e-08, 4.789e-10),
}  # fmt: skip


def rows(d7, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (120.092, 2.0, 1.58313),  # 1
        (13.545, 3.669, None),
        (32.942, 1.5, 1.65295),
        (14.729, 8.2, None),
        (22.038, 5.7, 1.883),  # 5
        (-65.192, 6.381, None),
        (0.0, d7, None),
        (-15.029, 1.5, 1.71736),
        (19.822, 3.859, 1.72916),
        (-30.703, 0.1, None),  # 10
        (33.251, 5.17, 1.497),
        (-13.952, 0.0, None),
        (0.0, 2.45, 1.51633),
        (0.0, d14, None),  # 14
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
