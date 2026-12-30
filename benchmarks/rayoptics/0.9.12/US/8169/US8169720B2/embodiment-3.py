"""Wide-angle lens with rear focus, 5 elements, 17.41 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.84  # no value depends on it

POSITIONS = {  # object distance, d5, d12
    1: (1e10, 5.0, 22.49),
    2: (100.08, 2.07, 25.42),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.803e-05, -2.121e-07, 5.315e-10),
    2: (0.0, 9.743e-07, -1.965e-07, -2.527e-09),
    9: (0.0, -2.318e-05, 1.332e-08, 0.0),
    10: (0.0, 2.632e-05, -2.122e-08, 1.55e-10),
}  # fmt: skip


def rows(d5, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (64.471, 1.8, 1.80466),  # 1
        (12.459, 11.144, None),
        (24.73, 5.8, 1.883),
        (-99.212, 10.614, None),
        (0.0, d5, None),  # 5
        (-11.347, 1.5, 1.71736),
        (45.785, 4.3, 1.72916),
        (-15.749, 0.1, None),
        (37.314, 4.8, 1.497),
        (-22.05, 0.0, None),  # 10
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
