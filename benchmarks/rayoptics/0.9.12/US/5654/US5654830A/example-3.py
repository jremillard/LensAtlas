"""Zoom lens, 5 elements, 36.3 to 70.2 mm, f/4.2 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (11.8481, 8.971785),
    2: (3.1383, 42.050854),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.00013779, -6.7508e-07, -8.5624e-09, 1.8845e-10, -2.1726e-12),
    3: (0.0, 6.8185e-05, -1.5924e-07, 7.2943e-09, -3.8777e-10, 3.367e-12),
    8: (0.0, 5.3813e-05, -5.1192e-07, 4.0197e-08, -7.7731e-10, 5.4059e-12),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (33.1783, 2.67, 1.7847),  # 1
        (15.4961, 1.72, None),
        (14.3811, 1.89, 1.58423),
        (15.5959, 2.11, None),
        (57.3968, 3.19, 1.58913),  # 5
        (-12.6154, 1.9, None),
        (0.0, d7, None),
        (-36.2297, 3.16, 1.58423),
        (-21.908, 4.56, None),
        (-11.097, 1.95, 1.83481),  # 10
        (-38.3569, d11, None),  # 11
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
