"""Projection television lens, 82.5 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1013.3  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0604, -1.66e-06, -1.64e-09, 1.07e-12, -2.61e-16, 2.68e-20, -5.22e-25),
    2: (0.0163, -6.26e-07, -1.5e-09, 2.37e-12, -1.13e-15, 2.13e-19, -6.29e-24),
    3: (0.0, 2.11e-06, 3.04e-10, 5.59e-13, -5.14e-16, 1.08e-19, 0.0),
    4: (17.7867, 1.41e-06, -2.77e-10, 2.34e-13, -1.69e-16, 3.96e-20, 0.0),
    7: (-64750000000000.0, -1.66e-06, 1.3e-09, -2.22e-12, 2.07e-15, -6.02e-19, -3.94e-24),
    8: (6.0732, 4.47e-07, 2.18e-10, 1.15e-12, -1.27e-15, 1.18e-18, -3.28e-22),
    9: (0.0, -9.95e-07, -5.67e-10, 2.07e-12, -1.59e-15, 4.45e-19, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (78.842, 7.21, 1.4924),  # 1
    (138.843, 13.29, None),
    (-284.661, 10.0, 1.4924),
    (-236.537, 3.3, None),
    (66.88, 22.0, 1.59137),  # 5
    (-1243.06, 16.03, None),
    (2142.18, 10.0, 1.4924),
    (-124.511, 24.87, None),
    (-46.797, 4.5, 1.4924),
    (-50.132, 12.6, 1.44703),  # 10
    (0.0, 14.1, 1.56232),
    (-350.0, 0.0, None),  # 12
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
out["image"] = focus(lens)
print(json.dumps(out))
