"""Camera lens, 7 elements, 30.6 to 22.67 mm, f/2.88 to 4.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d12
    1: (1e10, 1.78, 20.65),
    2: (51.51, 8.16, 14.27),
    3: (20.396, 16.05, 6.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.46808e-06, -3.8984e-07, 5.33152e-09, -2.84776e-11),
    2: (-5.763, 0.000208526, -2.44925e-06, 2.31805e-08, -1.07958e-10),
    9: (0.0, -2.5104e-05, -3.08365e-08, 1.04837e-09, -3.2445e-11),
    10: (0.0, 4.3524e-05, 1.2655e-07, -1.40153e-09, -1.40823e-11),
    11: (0.0, 6.8882e-05, -1.18294e-06, 7.63911e-09, -8.60382e-12),
    12: (0.0, 7.52909e-05, -1.42844e-06, 1.06381e-08, -2.32046e-11),
}  # fmt: skip


def rows(d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-44.446, 1.2, 1.58913),  # 1
        (14.422, 4.19, None),
        (29.896, 4.0, 1.762),
        (-29.896, 7.73, None),
        (0.0, 7.5, None),  # 5
        (-11.586, 1.0, 1.78472),
        (-136.109, 3.5, 1.79952),
        (-16.571, 0.1, None),
        (31.265, 5.17, 1.497),
        (-15.837, d10, None),  # 10
        (-116.043, 1.0, 1.53071),
        (18.443, d12, None),
        (-672.762, 3.05, 1.91082),
        (-42.321, 17.03, None),
        (0.0, 6.08, 1.51633),  # 15
        (0.0, 0.75, None),  # 16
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
