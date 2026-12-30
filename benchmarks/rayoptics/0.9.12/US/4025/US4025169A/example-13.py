"""Camera lens, 13 elements, 1 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    17: (-1.0, -0.19841317, -0.021897347),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.592, 0.117052, 1.62299),  # 1
    (1.32769, 0.418691, None),
    (6.22602, 0.117974, 1.62354),
    (1.63444, 0.288116, None),
    (-36.16198, 0.232183, 1.66946),  # 5
    (-2.7897, 0.004672, None),
    (3.77575, 0.089881, 1.71321),
    (1.17608, 0.531844, None),
    (-1.11123, 0.186795, 1.73764),
    (-1.49128, 0.009011, None),  # 10
    (4.2187, 0.41196, 1.7327),
    (-2.04042, 0.013735, None),
    (1.43571, 0.667893, 1.744),
    (4.91662, 0.051485, None),
    (12.5444, 0.10487, 1.75644),  # 15
    (1.34195, 0.322004, None),
    (0.0, 0.156762, 1.54814),
    (-3.11895, 0.079336, None),
    (-2.84169, 0.074429, 1.80518),
    (1.69106, 0.320337, 1.51009),  # 20
    (-2.06825, 0.00378, None),
    (-21.43097, 0.171855, 1.71328),
    (-2.4744, 0.004522, None),
    (-30.57726, 0.17609, 1.71368),
    (-1.93341, 1.3776, None),  # 25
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
