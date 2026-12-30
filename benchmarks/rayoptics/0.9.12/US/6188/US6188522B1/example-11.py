"""Projection lens, 11 elements, 10.47 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.52  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -3.73898e-05, -3.89188e-08, -7.88803e-11, 3.53978e-13),
    13: (0.0, 3.43331e-05, 2.1333e-07, -1.29478e-08, 3.25558e-10),
    18: (0.0, -3.59321e-05, -5.87387e-08, 1.08756e-10, -2.44805e-12),
    19: (0.0, 1.6876e-06, 9.00341e-09, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (81.939, 3.0, 1.618),  # 1
    (19.92, 8.0, None),
    (85.0, 3.0, 1.618),
    (26.404, 6.0, None),
    (-546.46, 5.0, 1.72825),  # 5
    (-55.202, 0.7, None),
    (42.166, 4.5, 1.49153),
    (29.003, 19.3, None),
    (232.308, 5.1, 1.62004),
    (-51.248, 2.5, 1.618),  # 10
    (36.607, 1.3, None),
    (27.949, 4.5, 1.49153),
    (-535.292, 14.0, None),
    (0.0, 11.5, None),
    (-104.493, 2.0, 1.72825),  # 15
    (51.323, 7.2, 1.497),
    (-20.307, 0.7, None),
    (-47.862, 3.0, 1.49153),
    (-111.889, 1.1, None),
    (157.013, 9.0, 1.497),  # 20
    (-20.701, 5.0, None),
    (0.0, 24.0, 1.5168),
    (0.0, 13.3, None),  # 23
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
