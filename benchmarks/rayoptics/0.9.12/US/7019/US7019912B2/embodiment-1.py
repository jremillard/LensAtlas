"""Zoom lens, 4 elements, 3.2 to 6 mm, f/2.8 to 3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.16  # no value depends on it

POSITIONS = {  # d2, d6, d8, d10
    1: (4.3, 0.49, 1.26, 0.51),
    2: (1.65, 3.14, 1.26, 0.51),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.012184, 0.00045292, -0.0080898),
    4: (0.0, 0.040594, -0.017022, 0.0),
    6: (-1.0, -0.012596, 0.015171, 0.0050995),
    7: (0.0, 0.013489, -0.00044215, 0.0),
    8: (0.0, 0.052724, -0.0060178, 0.0),
}  # fmt: skip


def rows(d2, d6, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.8, 1.48749),  # 1
        (3.146, d2, None),
        (1.943, 1.77, 1.48749),
        (-1.937, 0.34, None),
        (-2.095, 0.7, 1.58547),  # 5
        (8.622, d6, None),
        (5.712, 1.35, 1.49176),
        (-15.482, d8, None),
        (0.0, 0.5, 1.51633),
        (0.0, d10, None),  # 10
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
