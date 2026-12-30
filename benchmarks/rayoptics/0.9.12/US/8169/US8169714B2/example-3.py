"""Zoom lens, 11 elements, 9.18 to 17.64 mm, f/4.08 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d6, d20
    1: (22.709, 18.281388),
    2: (1.5, 31.042082),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (207.6, 2.493e-05, -1.316e-07, 4.345e-10, -5.985e-13, 0.0),
    2: (-0.859, -4.46e-05, 1.766e-07, -5.948e-09, 3.483e-11, -7.197e-14),
    3: (-0.1445, -3.773e-06, 1.829e-07, 2.361e-10, -1.848e-12, 0.0),
    4: (0.0, 8.459e-05, 4.913e-07, 6.382e-10, -3.051e-12, 0.0),
    19: (0.0, -5.724e-05, 3.097e-07, -1.306e-09, 1.094e-11, 0.0),
    20: (-1.277, 4.148e-06, 4.384e-08, 2.274e-09, 2.946e-12, 0.0),
}  # fmt: skip


def rows(d6, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (270.0, 2.5, 1.8061),  # 1
        (9.581, 7.868, None),
        (-29.53, 1.9, 1.5831),
        (131.709, 1.679, None),
        (23.237, 3.55, 1.8052),  # 5
        (199.46, d6, None),
        (91.294, 1.94, 1.5508),
        (-54.84, 3.883, None),
        (0.0, 1.0, None),
        (16.352, 3.235, 1.6983),  # 10
        (-502.856, 0.2, None),
        (95.47, 5.375, 1.4875),
        (-22.204, 0.9, 1.9037),
        (14.744, 5.608, 1.497),
        (-25.369, 0.2, None),  # 15
        (882.016, 3.758, 1.6129),
        (-11.915, 1.1, 1.883),
        (29.134, 0.35, None),
        (21.255, 5.2, 1.5825),
        (-17.042, d20, None),  # 20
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
print(json.dumps(out))
