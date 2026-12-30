"""Projection lens for a television tube, 140.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2849.542  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.276728, -6.57396e-08, 1.81305e-11, -2.05549e-15, -1.91032e-20),
    2: (-0.747567, 3.76382e-08, 3.02222e-11, -2.66849e-15, 1.90541e-19),
    9: (15.500683, -9.61652e-07, 3.53007e-11, -2.04995e-15, 3.22321e-18),
    10: (6.609232, -1.02535e-06, 1.38731e-10, -1.65659e-14, 3.33257e-18),
    11: (-7.265274, -1.57793e-06, -3.39863e-10, 8.96738e-14, -3.4237e-17),
    12: (-12.370288, -1.31854e-06, -4.23951e-10, 1.05263e-13, -2.51929e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (133.348, 7.623, 1.492),  # 1
    (182.339, 27.949, None),
    (-345.322, 10.0, 1.5168),
    (-655.715, 26.093, None),
    (102.85, 26.0, 1.5891),  # 5
    (2025.335, 1.375, None),
    (477.827, 15.644, 1.5168),
    (-520.634, 20.422, None),
    (-273.105, 8.251, 1.492),
    (-194.406, 30.667, None),  # 10
    (199.693, 8.317, 1.492),
    (402.35, 20.617, None),
    (-64.654, 4.0, 1.5168),
    (-95.0, 7.0, None),
    (-95.0, 3.5, 1.62),  # 15
    (0.0, 15.0, 1.3997),
    (0.0, 7.0, 1.5374),  # 17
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["p1_over_p0"] = None  # this program cannot calculate it
print(json.dumps(out))
