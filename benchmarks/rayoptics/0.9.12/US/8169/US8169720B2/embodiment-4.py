"""Wide-angle lens with rear focus, 5 elements, 17.8 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.86  # no value depends on it

POSITIONS = {  # object distance, d5, d12
    1: (1e10, 4.999, 23.01),
    2: (100.01, 1.926, 26.08),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.682e-05, -2.23e-07, 6.111e-10),
    2: (0.0, -5.488e-07, -2.531e-07, -2.43e-09),
    9: (0.0, -2.638e-05, 1.278e-08, 0.0),
    10: (0.0, 2.645e-05, -1.278e-08, 1.43e-10),
}  # fmt: skip


def rows(d5, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (57.055, 1.8, 1.80466),  # 1
        (12.274, 11.264, None),
        (24.829, 5.8, 1.883),
        (-103.689, 10.478, None),
        (0.0, d5, None),  # 5
        (-11.782, 1.5, 1.71736),
        (46.196, 4.0, 1.72916),
        (-16.723, 0.1, None),
        (41.758, 4.6, 1.497),
        (-20.012, 0.0, None),  # 10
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
