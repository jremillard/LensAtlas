"""Camera lens, 11 elements, 1 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    17: (-1.0, -0.1645779),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.5, 0.085, 1.717),  # 1
    (0.91, 0.475, None),
    (-3.5, 0.06, 1.621),
    (159.0, 0.21, None),
    (-26.909, 0.12, 1.788),  # 5
    (-2.4, 0.1636, None),
    (0.9097, 0.0708, 1.788),
    (0.669, 0.32548, None),
    (1.067, 0.305, 1.744),
    (-0.9097, 0.079, 1.58),  # 10
    (15.9, 0.0754, None),
    (-6.885, 0.108, 1.57),
    (-1.955, 0.1706, None),
    (-0.992, 0.223, 1.733),
    (-1.067, 0.06, 1.823),  # 15
    (2.088, 0.05, None),
    (26.909, 0.11, 1.788),
    (-1.207, 0.001, None),
    (-3.004, 0.09591, 1.788),
    (-1.06212, 1.3451, None),  # 20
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
out["bf"] = focus(lens)
print(json.dumps(out))
