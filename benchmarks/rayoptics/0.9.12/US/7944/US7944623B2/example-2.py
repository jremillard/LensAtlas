"""Projection lens, 13 elements, 7.083 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.77, 3.92e-06, -6.11e-09, 7.11e-12, -4.44e-15, 1.53e-18, -2.16e-22),
    2: (-1.16, 1e-05, -9.76e-09, -1.68e-12, -2.83e-15, 5.99e-18, -2.03e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (55.839, 5.482, 1.491756),  # 1
    (19.06, 14.142, None),
    (37.946, 3.099, 1.715493),
    (18.843, 17.834, None),
    (-67.181, 1.6, 1.810563),  # 5
    (24.946, 17.002, None),
    (56.954, 1.6, 1.84666),
    (25.449, 12.454, 1.68904),
    (-85.116, 0.1, None),
    (27.521, 9.639, 1.547657),  # 10
    (-193.818, 1.202, None),
    (24.025, 1.6, 1.804),
    (14.543, 2.503, None),
    (21.834, 3.528, 1.661069),
    (42.652, 5.722, None),  # 15
    (35.315, 4.603, 1.511912),
    (-15.634, 3.089, 1.804),
    (18.084, 7.2, 1.496999),
    (-23.493, 0.1, None),
    (0.0, 0.244, None),  # 20
    (36.237, 1.6, 1.834233),
    (16.113, 5.181, 1.496999),
    (-19.48, 21.5, None),
    (0.0, 3.0, 1.48749),
    (0.0, 0.483, None),  # 25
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
