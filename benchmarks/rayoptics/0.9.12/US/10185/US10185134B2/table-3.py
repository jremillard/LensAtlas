"""Lens in the form of a ball with a negative lens in front, 190 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-2.0115, 2.8555e-05, -8.831e-12, 3.9646e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.336, 3.537, 1.7885),  # 1
    (20.885, 0.01, 1.56),
    (20.875, 1.419, 1.5938),
    (7.075, 3.0, None),
    (3.384, 1.007, 1.5145),  # 5
    (2.377, 0.077, None),
    (2.3, 1.1, 1.883),
    (1.2, 0.005, None),
    (1.195, 2.39, 1.713),
    (-1.195, 0.01, 1.56),  # 10
    (-1.205, 1.348, 2.0033),
    (-2.553, 0.249, None),
    (-2.802, 1.009, 1.5111),
    (-3.811, 1.26, None),
    (-4.898, 1.0, 1.54),  # 15
    (-5.898, 0.01, 1.56),  # 16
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
out["image"] = focus(lens)
print(json.dumps(out))
