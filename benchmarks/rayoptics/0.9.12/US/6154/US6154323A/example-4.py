"""Compact zoom with a diffractive surface, 39.34 to 126.06 mm, example 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13
    1: (15.85172, 8.5),
    2: (6.4179, 40.14),
    3: (2.2, 85.47),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.000289831, -2.22516e-06, 2.48012e-08, -1.00512e-10, -5.26201e-13, 0.0),
    2: (0.0, -0.000280786, -2.06248e-06, 4.0618e-08, 9.62828e-11, -3.81457e-12, 0.0),
    5: (0.0, 4.95144e-09, -2.35989e-10, 8.84465e-12, -1.11437e-13, 0.0, 0.0),
    9: (6.0886, 6.91205e-05, 4.14044e-07, -5.08179e-08, 1.35899e-09, -1.38032e-11, 5.27927e-14),
    10: (0.0, -2.31922e-05, 1.66104e-06, -9.16356e-08, 1.80389e-09, -1.60924e-11, 5.56586e-14),
    11: (0.0, -2.31925e-05, 1.66111e-06, -9.16395e-08, 1.80393e-09, -1.60924e-11, 5.56572e-14),
}  # fmt: skip


def rows(d8, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (24.93378, 2.5, 1.7495),  # 1
        (14.52044, 2.13251, None),
        (23.68137, 1.5, 1.52542),
        (23.68911, 0.0, 1001.0),
        (23.68975, 1.0, None),  # 5
        (79.31825, 3.19253, 1.56384),
        (-13.0868, 1.7, None),
        (0.0, d8, None),
        (-46.28467, 3.2, 1.52542),
        (-21.90258, 0.0, 1001.0),  # 10
        (-21.90309, 4.12375, None),
        (-10.84945, 1.0, 1.6968),
        (-56.22159, d13, None),  # 13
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
