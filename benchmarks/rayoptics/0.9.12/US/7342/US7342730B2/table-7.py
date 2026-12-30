"""Zoom lens, 12 elements, 4.16 to 32.02 mm, f/2.87 to 4.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.21  # no value depends on it

POSITIONS = {  # d3, d11, d19, d21, d23, d25
    1: (1.5, 16.704, 1.0, 3.037, 2.325, 1.106316),
    2: (15.672, 4.673, 4.122, 1.97, 7.042, 1.104395),
    3: (31.65, 1.0, 1.0, 18.591, 2.329, 1.102651),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.0, -9.55241e-05, -9.28843e-07, 1.60397e-08, -2.48322e-10),
    13: (-1.0, 2.81402e-05, -1.49134e-05, 9.51461e-07, -2.72534e-08),
    14: (-1.0, 0.000135614, -1.85925e-05, 1.18108e-06, -3.43964e-08),
    21: (-1.0, 4.10091e-05, 5.96478e-06, -3.2076e-07, 8.47638e-09),
}  # fmt: skip


def rows(d3, d11, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (35.373, 1.0, 1.84666),  # 1
        (22.035, 6.3, 1.72),
        (171.286, d3, None),
        (44.699, 0.9, 1.883),
        (9.14, 3.12, None),  # 5
        (300.0, 1.0, 1.805),
        (7.899, 2.63, None),
        (15.539, 3.17, 1.84666),
        (-21.981, 1.46, None),
        (-11.663, 0.8, 1.83481),  # 10
        (-68.219, d11, None),
        (0.0, 0.5, None),
        (8.834, 2.76, 1.68864),
        (-30.817, 0.1, None),
        (9.956, 2.17, 1.497),  # 15
        (45.581, 1.0, 1.84666),
        (6.085, 0.89, None),
        (51.343, 1.8, 1.48749),
        (-17.886, d19, None),
        (-537.71, 1.58, 1.51633),  # 20
        (-32.645, d21, None),
        (12.14, 1.93, 1.51503),
        (29.136, d23, None),
        (0.0, 1.22, 1.5168),
        (0.0, d25, None),  # 25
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
