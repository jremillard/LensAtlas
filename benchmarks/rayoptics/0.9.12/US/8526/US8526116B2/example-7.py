"""Zoom lens, 13 elements, 5 to 48.1 mm, f/3.94 to 6.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.25  # no value depends on it

POSITIONS = {  # d8, d14, d15, d23, d25
    1: (0.5, 13.78, 5.94, 8.09, 1.4),
    2: (7.05, 7.23, 2.21, 9.94, 3.29),
    3: (13.51, 0.78, 0.93, 3.57, 10.94),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -5.0431e-05, -2.44765e-07, 2.47491e-10),
    6: (0.0, 1.98396e-06, -2.57276e-07, -6.27553e-10),
    9: (0.0, -0.000372445, -9.80828e-06, 5.60749e-07),
    10: (0.0, -0.00135287, -4.86456e-05, -3.70033e-06),
    16: (0.0, -4.58767e-05, 1.66566e-06, -1.18212e-07),
    17: (0.0, -9.44377e-05, -3.59387e-06, -4.66235e-07),
    23: (0.0, 0.000821514, 8.38794e-06, 2.1961e-06),
    27: (0.0, -1.72418e-05, 7.65004e-05, -3.48336e-06),
    28: (0.0, -0.000894023, 9.6444e-05, -3.77249e-06),
}  # fmt: skip


def rows(d8, d14, d15, d23, d25):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (-42.881, 0.6, 1.91082),  # 1
        (24.081, 1.37, None),
        (0.0, 12.5, 1.90366),
        (0.0, 0.2, None),
        (34.329, 2.53, 1.4971),  # 5
        (-17.897, 0.2, None),
        (13.249, 2.21, 1.497),
        (-286.719, d8, None),
        (57.052, 0.45, 1.8061),
        (4.18, 2.56, None),  # 10
        (-8.766, 0.4, 1.7725),
        (-21.921, 0.2, None),
        (19.245, 1.29, 1.92286),
        (-35.971, d14, None),
        (0.0, d15, None),  # 15
        (6.83, 2.05, 1.58313),
        (30.554, 0.2, None),
        (8.801, 2.48, 1.51633),
        (-6.508, 0.4, 1.7725),
        (41.847, 0.75, None),  # 20
        (16.971, 0.4, 1.91082),
        (5.069, 2.49, 1.4971),
        (-13.422, d23, None),
        (-11.405, 0.4, 1.883),
        (38.665, d25, None),  # 25
        (30.0, 2.08, 1.53071),
        (-10.549, 0.6, None),
        (0.0, 0.3, 1.51633),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.51633),  # 30
        (0.0, 0.37, None),  # 31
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
