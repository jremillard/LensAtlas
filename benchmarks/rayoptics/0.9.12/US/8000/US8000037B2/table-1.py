"""Miniature camera lens, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2626, -0.03537, -0.4638, 2.01, -3.185, -9.518, 34.42, -35.61, 9.604, 2.944),
    4: (6.205, 0.009448, -0.2448, 2.828, -11.71, 1.334, 54.92, 13.66, -30.19, -327.1),
    5: (-35.95, -0.4986, 0.4747, -6.496, 8.956, 17.09, -59.82, -29.28, -78.29, -239.5),
    8: (-1000.0, 0.07714, -0.1096, 0.04982, 0.0001557, -0.008714, -0.001259, 0.001202, 0.0002678, -8.898e-05),
    9: (-2.494, 0.143, -0.02416, -0.004832, 0.0008509, 0.0006818, -0.0001263, 0.0, 0.0, 0.0),
    12: (-1000.0, 0.1857, -0.3212, 0.1556, -0.01705, -0.005055, 0.0004659, 0.0002479, 2.593e-05, -1.654e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.926, 0.35, 1.507),  # 1
    (0.0, 0.385, 1.587),
    (0.0, 0.092, 1.574),
    (5.0, 0.4, None),
    (-4.704, 0.224, 1.574),  # 5
    (0.0, 0.797, 1.587),
    (0.0, 0.231, 1.574),
    (-215.669, 0.16, None),
    (-1.863, 0.05, 1.574),
    (0.0, 0.3, 1.587),  # 10
    (0.0, 0.13, 1.574),
    (6.849, 0.058, None),  # 12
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
