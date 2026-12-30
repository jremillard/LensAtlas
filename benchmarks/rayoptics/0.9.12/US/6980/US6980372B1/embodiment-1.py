"""Compact camera lens of three plastic lenses, f/3.4, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.3005, -0.864, 13.98, -389.2, 5465.0),
    2: (9.062, 4.608, -155.2, 46150.0, -1069000.0),
    5: (0.1593, 2.511, 681.5, -36530.0, 689600.0),
    6: (-0.2442, 7.378, 65.53, -912.8, 1577.0),
    7: (-1.211, -0.124, 0.5397, 31.75, -39.43),
    8: (-2.361, -5.596, 17.49, -79.91, 431.2),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.296, 0.2704, 1.525),  # 1
    (0.72, 0.0148, None),
    (0.0, 0.0123, None),
    (0.0, 0.0492, None),
    (-0.31, 0.2459, 1.525),  # 5
    (-0.446, 0.0369, None),
    (1.416, 0.2007, 1.525),
    (1.808, 0.0608, None),
    (0.0, 0.114, 1.5),
    (0.0, 0.228, None),  # 10
    (0.0, -0.0008691042, None),  # 11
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
out["image"] = focus(lens)
print(json.dumps(out))
