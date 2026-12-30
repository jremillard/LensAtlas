"""Projection television lens, 79.18 mm, F/0.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 870.406  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.1357, -9.7e-07, -2.32e-09, 1.29e-12, -2.65e-16, 1.74e-20),
    2: (7.4209, 1.42e-07, -1.81e-09, 2.4e-12, -1.05e-15, 1.81e-19),
    3: (-22.7609, 2.16e-06, 2.99e-10, 5.37e-13, -5.31e-16, 1.02e-19),
    4: (22.3997, 1.28e-06, -3.46e-10, 2.36e-13, -1.6e-16, 3.7e-20),
    7: (64560.0, -1.57e-06, 4.45e-10, -1.11e-12, 1.1e-15, -3.2e-19),
    8: (3.2279, -1.09e-07, 8.09e-10, -1.51e-12, 1.72e-15, -5.51e-19),
    9: (0.0807, -9.2e-07, -1.44e-09, 2.4e-12, -1.36e-15, 2.06e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (80.182, 7.35, 1.4924),  # 1
    (190.786, 12.613, None),
    (-313.608, 10.0, 1.4924),
    (-223.586, 0.1, None),
    (76.279, 22.0, 1.59137),  # 5
    (-555.563, 12.68, None),
    (9889.098, 10.0, 1.4924),
    (-104.293, 23.651, None),
    (-43.055, 4.5, 1.4924),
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
