"""Zoom lens, 19 elements, 4.49 to 175.53 mm, f/1.65 to 4.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 0.22  # no value depends on it

POSITIONS = {  # d8, d16, d27, d30, d33
    1: (0.65, 56.74, 1.63, 2.72, 5.456363),
    2: (38.37, 8.32, 10.08, 4.97, 5.481546),
    3: (46.65, 1.8, 3.79, 9.51, 5.459099),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (-0.579054, 1.7805e-05, 2.7541e-07, -1.14817e-09, -1.14305e-11),
    20: (0.0, 6.61434e-05, 9.04837e-07, -2.13772e-08, 1.62997e-10),
}  # fmt: skip


def rows(d8, d16, d27, d30, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (91.74, 1.48, 1.804),  # 1
        (43.036, 6.15, 1.497),
        (3220.821, 0.15, None),
        (100.174, 1.32, 1.6968),
        (35.933, 5.88, 1.497),  # 5
        (1422.235, 0.15, None),
        (35.532, 5.64, 1.497),
        (820.613, d8, None),
        (100.951, 0.72, 1.83481),
        (8.389, 4.09, None),  # 10
        (-72.599, 0.52, 1.7725),
        (22.292, 2.74, None),
        (-16.289, 0.51, 1.6968),
        (604.24, 0.1, None),
        (35.832, 3.24, 1.85478),  # 15
        (-25.369, d16, None),
        (14.535, 5.28, 1.497),
        (73.334, 2.75, None),
        (13.721, 4.12, 1.62263),
        (71.195, 0.61, None),  # 20
        (271.349, 0.6, 1.74951),
        (9.233, 4.58, 1.497),
        (-79.022, 0.18, None),
        (0.0, 1.19, None),
        (19.389, 3.43, 1.497),  # 25
        (-10.904, 0.5, 1.713),
        (-45.906, d27, None),
        (-362.66, 1.86, 1.95906),
        (-10.888, 0.5, 1.91082),
        (8.215, d30, None),  # 30
        (12.173, 3.41, 1.60311),
        (-8.067, 0.5, 1.84666),
        (-13.841, d33, None),  # 33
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
