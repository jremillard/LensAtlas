"""Projection television lens, 83.85 mm, F/1.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1044.755  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0957, -1.65e-06, -1.62e-09, 1.07e-12, -2.62e-16, 2.63e-20, -5.16e-25),
    2: (0.4893, -5.99e-07, -1.49e-09, 2.38e-12, -1.12e-15, 2.14e-19, -6.75e-24),
    3: (6.2517, 2.07e-06, 3.1e-10, 5.63e-13, -5.14e-16, 1.07e-19, -7.16e-25),
    4: (17.8616, 1.46e-06, -2.97e-10, 2.25e-13, -1.7e-16, 3.98e-20, 3.48e-25),
    7: (-64750000000000.0, -1.75e-06, 1.1e-09, -2.35e-12, 2.06e-15, -5.56e-19, -8.28e-24),
    8: (5.9063, 3.53e-07, 1.19e-10, 1.12e-12, -1.32e-15, 1.15e-18, -2.86e-22),
    9: (-0.1718, -6.39e-08, -1.25e-09, 2.25e-12, -1.42e-15, 4.29e-19, -6.11e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (77.631, 7.076, 1.4924),  # 1
    (128.327, 12.89, None),
    (-290.988, 10.0, 1.4924),
    (-228.167, 2.758, None),
    (71.333, 22.0, 1.59137),  # 5
    (-888.869, 18.419, None),
    (906.304, 10.0, 1.4924),
    (-110.0, 24.819, None),
    (-46.469, 5.5, 1.4924),
    (-11169.748, 12.6, 1.44703),  # 10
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
