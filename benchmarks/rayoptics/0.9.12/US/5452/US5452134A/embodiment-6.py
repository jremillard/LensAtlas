"""Zoom lens, 6 elements, 36 to 77.6 mm, f/4.1 to 5.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13
    1: (30.04534, 48.93247),
    2: (3.84967, 80.69459),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -4.7942e-06, -1.1198e-08, -2.6899e-12, -4.1236e-13),
}  # fmt: skip


def rows(d4, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (80.8811, 1.6, 1.796681),  # 1
        (18.0272, 7.1307, None),
        (24.0548, 2.65, 1.860741),
        (33.8315, d4, None),
        (0.0, 0.4, None),  # 5
        (25.4902, 3.65, 1.5168),
        (-72.8555, 0.1, None),
        (20.4526, 3.8, 1.56384),
        (909.5865, 0.65, None),
        (-66.7942, 6.5, 1.80384),  # 10
        (17.6263, 1.8, None),
        (-506.0917, 2.2, 1.67003),
        (-28.8896, d13, None),  # 13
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
