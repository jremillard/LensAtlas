"""Zoom lens, 6 elements, 1 to 2.826 mm, f/2.88 to 5.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (2.369, 1.225, 0.3, 0.196),
    2: (1.079, 2.051, 0.3, 0.196),
    3: (0.346, 3.378, 0.3, 0.196),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.987, 0.21279, -0.06147, 0.0, 0.0),
    6: (-0.3942, -0.0062924, 0.12817, -0.47535, 0.94302),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (15.3786, 0.134, 1.7725),  # 1
        (0.881, 0.449, None),
        (1.813, 0.17, 1.84666),
        (3.9849, d4, None),
        (0.0, 0.013, None),  # 5
        (0.7917, 0.429, 1.8061),
        (1.799, 0.107, 1.92286),
        (0.6948, 0.077, None),
        (2.2859, 0.186, 1.72916),
        (-2.9293, d10, None),  # 10
        (2.0847, 0.229, 1.497),
        (87.2758, d12, None),
        (0.0, 0.437, 1.51633),
        (0.0, d14, None),  # 14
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
