"""Zoom lens, 19 elements, 4.51 to 176.16 mm, f/1.65 to 4.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.23  # no value depends on it

POSITIONS = {  # d8, d16, d27, d30, d33
    1: (0.7, 53.58, 2.58, 3.61, 5.406692),
    2: (38.42, 8.55, 10.82, 2.68, 5.417261),
    3: (46.7, 1.8, 2.33, 9.64, 5.364047),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-0.0837374, -1.43773e-05, 1.23413e-07, -5.97861e-09, -3.48654e-12),
    21: (0.0, 5.66176e-05, 7.26902e-07, -2.23059e-08, 1.62997e-10),
}  # fmt: skip


def rows(d8, d16, d27, d30, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (83.647, 1.38, 1.804),  # 1
        (42.555, 6.23, 1.497),
        (-1070.31, 0.15, None),
        (115.528, 1.22, 1.6968),
        (34.752, 5.74, 1.497),  # 5
        (1129.387, 0.15, None),
        (34.713, 5.82, 1.497),
        (566.508, d8, None),
        (113.683, 0.72, 1.83481),
        (7.887, 4.02, None),  # 10
        (-36.303, 0.52, 1.7725),
        (28.652, 1.95, None),
        (-18.97, 0.51, 1.6968),
        (79.912, 0.1, None),
        (28.826, 4.79, 1.85478),  # 15
        (-25.913, d16, None),
        (14.579, 5.38, 1.497),
        (129.112, 1.8, None),
        (0.0, 1.4, None),
        (14.799, 3.62, 1.58913),  # 20
        (54.168, 0.7, None),
        (1535.991, 0.6, 1.74951),
        (9.712, 5.28, 1.497),
        (-57.935, 0.15, None),
        (23.823, 3.43, 1.497),  # 25
        (-12.979, 0.5, 1.713),
        (-33.534, d27, None),
        (-157.96, 2.0, 1.95906),
        (-10.076, 0.5, 1.91082),
        (9.874, d30, None),  # 30
        (11.812, 4.37, 1.60311),
        (-7.354, 0.5, 1.84666),
        (-13.671, d33, None),  # 33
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
