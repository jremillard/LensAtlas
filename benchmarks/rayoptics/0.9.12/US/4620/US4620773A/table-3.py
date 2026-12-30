"""Projection television lens, F/0.95, with the face plate of the tube. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 1255.7  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.96, -3.42e-08, -2.68e-11, 4.74e-15, -4.01e-19),
    3: (0.0, 1.16e-07, -2.94e-11, 3.76e-16, -1.99e-19),
    6: (0.0, 1.01e-06, -8.43e-10, 4.95e-13, -1.17e-16),
    7: (-0.3, 7.57e-07, -1.38e-10, 1.7e-13, -1.02e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (242.7, 10.0, 1.4936),  # 1
    (0.0, 115.0, None),
    (101.1, 32.0, 1.4936),
    (-230.0, 1.11, None),
    (80.8, 20.0, 1.4936),  # 5
    (100.0, 51.0, None),
    (-64.0, 5.0, 1.4936),
    (0.0, 8.4, None),
    (0.0, 10.0, 1.5403),
    (5000.0, 0.0, None),  # 10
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
