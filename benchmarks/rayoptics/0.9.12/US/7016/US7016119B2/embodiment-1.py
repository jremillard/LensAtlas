"""Zoom lens, 4 elements, 2 to 4 mm, f/2.8 to 4.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.1  # no value depends on it

POSITIONS = {  # d2, d7, d11
    1: (1.88, 0.3, 0.3598663),
    2: (0.42, 1.71, 0.3631073),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0059022, 0.0, 0.0),
    4: (0.0, -0.046124, 0.18269, -0.34874),
    5: (0.0, 0.34242, 0.0, 0.61481),
    8: (0.0, -0.019727, 0.012566, 0.0),
    9: (0.0, -0.017928, 0.0079744, 0.0),
}  # fmt: skip


def rows(d2, d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (73.462, 0.7, 1.48749),  # 1
        (1.609, d2, None),
        (0.0, 0.2, None),
        (0.94, 1.04, 1.48749),
        (-11.244, 0.16, None),  # 5
        (12.746, 0.7, 1.62004),
        (2.374, d7, None),
        (19.388, 0.96, 1.49176),
        (-3.845, 0.2, None),
        (0.0, 0.5, 1.51633),  # 10
        (0.0, d11, None),  # 11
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
