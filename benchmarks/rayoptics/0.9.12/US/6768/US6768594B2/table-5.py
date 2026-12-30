"""Projection television lens, 67.24 mm, F/0.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 869.251  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.1487, -1.2e-06, -2.22e-09, 1.22e-12, -3e-16, 3.21e-20),
    2: (10.4184, 1.83e-07, -1.99e-09, 2.35e-12, -1.07e-15, 1.7e-19),
    3: (-398.4178, 1.93e-06, 2.98e-10, 5.43e-13, -5.19e-16, 1.22e-19),
    4: (24.4865, 8.56e-07, -3e-10, 3.28e-13, -1.24e-16, 3e-20),
    7: (-13950000000.0, -1.07e-06, 4.79e-10, -9.34e-13, 5.9e-16, -1.9e-19),
    8: (4.5591, -3.45e-07, 1.29e-09, -1.95e-12, 1.54e-15, -4.53e-19),
    9: (-0.1864, -5.37e-07, -6.54e-10, 2.97e-12, -2.62e-15, -4.53e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (83.391, 7.35, 1.4924),  # 1
    (199.357, 12.799, None),
    (-1322.507, 10.0, 1.4924),
    (-301.112, 0.38, None),
    (93.952, 22.0, 1.59137),  # 5
    (-171.334, 19.376, None),
    (133.901, 10.0, 1.4924),
    (-128.965, 17.64, None),
    (-37.553, 4.5, 1.4924),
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
