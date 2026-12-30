"""Zoom lens, 6 elements, 39.77 to 121 mm, f/5.35 to 13.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13
    1: (10.1389, 9.070333),
    2: (3.6929, 38.842544),
    3: (0.95, 77.386519),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.5187e-05, 6.8236e-07, -4.4159e-09, 7.2364e-10),
    2: (0.0, 2.5035e-05, 8.3581e-07, 1.2126e-08, 4.4769e-10),
    3: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    7: (0.0, 0.00026402, 1.4483e-06, -1.0587e-08, 1.4041e-09),
    8: (0.0, 0.000601, -1.1632e-05, 1.0772e-07, 1.4071e-10),
    10: (-131300.0, -0.00070245, 1.0971e-05, 2.2681e-08, -1.5196e-09),
    11: (0.0, -0.00024274, 9.5356e-07, 7.4495e-08, -8.2675e-10),
    12: (0.0, -2.2809e-05, -3.0994e-07, 4.2226e-08, -7.9776e-11),
}  # fmt: skip


def rows(d7, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-11.8065, 0.6186, 1.788),  # 1
        (-33.997, 0.2, None),
        (12.4545, 2.9529, 1.497),
        (-15.8967, 3.1244, None),
        (0.0, 0.6, None),  # 5
        (33.085, 0.6424, 1.48749),
        (91.9667, d7, None),
        (-22.9955, 0.6201, 1.7859),
        (-42.3545, 0.5762, None),
        (-849.0712, 3.6, 1.84666),  # 10
        (-36.0139, 4.0019, None),
        (-8.906, 2.6533, 1.7725),
        (-26.385, d13, None),  # 13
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
