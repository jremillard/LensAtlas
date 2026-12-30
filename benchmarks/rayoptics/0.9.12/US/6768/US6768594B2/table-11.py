"""Projection television lens, 89.29 mm, F/1.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1105.749  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.1056, -1.48e-06, -1.66e-09, 1.06e-12, -2.59e-16, 2.8e-20, -1.04e-24),
    2: (-1.4803, -6.83e-07, -1.53e-09, 2.36e-12, -1.11e-15, 2.18e-19, -9.87e-24),
    3: (5.7831, 2e-06, 3.58e-10, 5.75e-13, -5.15e-16, 1.05e-19, -1.74e-24),
    4: (15.6998, 1.59e-06, -3.23e-10, 2.13e-13, -1.76e-16, 3.76e-20, -3.76e-25),
    7: (-64750000000000.0, -1.1e-06, 1.6e-09, -2.17e-12, 1.91e-15, -7.74e-19, 8.65e-23),
    8: (1.989, 6.75e-07, 4.32e-10, 1.17e-12, -1.44e-15, 1.04e-18, -2.83e-22),
    9: (-0.0371, 7.47e-07, -1.28e-09, 2.15e-12, -1.39e-15, 4.46e-19, -4.35e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (77.799, 7.64, 1.4924),  # 1
    (145.501, 12.128, None),
    (-238.802, 10.0, 1.4924),
    (-284.661, 8.474, None),
    (67.445, 22.0, 1.59137),  # 5
    (-1119.491, 17.092, None),
    (1620.262, 9.939, 1.4924),
    (-151.434, 27.451, None),
    (-47.722, 5.5, 1.4924),
    (-252.273, 12.6, 1.44703),  # 10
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
