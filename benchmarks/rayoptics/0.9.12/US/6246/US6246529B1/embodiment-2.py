"""Zoom lens, 12 elements, 20.6 to 34 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11, d23
    1: (15.704, 7.823, 36.89797),
    2: (1.2, 2.892, 54.053712),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, -9.128e-06, -2.723e-08, -1.768e-11),
}  # fmt: skip


def rows(d7, d11, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (49.958, 1.5, 1.7725),  # 1
        (18.055, 7.133, None),
        (77.021, 1.5, 1.804),
        (23.434, 0.28, 1.53256),
        (18.523, 9.645, None),  # 5
        (37.751, 3.237, 1.84666),
        (85.635, d7, None),
        (44.844, 5.556, 1.51742),
        (-24.795, 0.912, None),
        (-23.374, 1.5, 1.8061),  # 10
        (-57.231, d11, None),
        (0.0, 0.9, None),
        (40.468, 7.0, 1.57099),
        (-47.043, 0.1, None),
        (26.971, 4.522, 1.48749),  # 15
        (-26.971, 1.5, 1.83481),
        (52.869, 5.053, None),
        (58.927, 2.0, 1.84666),
        (23.385, 1.307, None),
        (-377.425, 2.467, 1.6516),  # 20
        (-29.833, 0.1, None),
        (-66.632, 1.868, 1.6516),
        (-42.526, d23, None),  # 23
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
