"""Projection television lens, 81.34 mm, F/0.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 865.086  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0636, -1.09e-06, -2.19e-09, 1.26e-12, -2.83e-16, 2.45e-20),
    2: (0.9268, -2.52e-08, -2e-09, 2.42e-12, -1.02e-15, 1.67e-19),
    3: (-0.2952, 2.11e-06, 2.99e-10, 5.58e-13, -5.14e-16, 1.08e-19),
    4: (18.2411, 1.4e-06, -2.73e-10, 2.37e-13, -1.68e-16, 3.96e-20),
    7: (-80540.0, -1.16e-06, 5.98e-10, -9.74e-13, 1.11e-15, -3.8e-19),
    8: (1.5439, 1.71e-07, 1.03e-09, -1.44e-12, 1.73e-15, -5.47e-19),
    9: (0.0805, -8.4e-07, -7.53e-10, 2.16e-12, -1.54e-15, 4.08e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (78.379, 7.35, 1.4924),  # 1
    (167.881, 13.891, None),
    (-292.697, 10.0, 1.4924),
    (-229.024, 1.651, None),
    (71.598, 22.0, 1.59137),  # 5
    (-883.919, 14.128, None),
    (10000.0, 10.0, 1.4924),
    (-119.682, 24.695, None),
    (-45.286, 4.5, 1.4924),
    (-50.132, 12.8, 1.44703),  # 10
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
