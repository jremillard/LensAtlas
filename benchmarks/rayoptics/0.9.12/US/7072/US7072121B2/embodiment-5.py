"""Zoom lens, 3 elements, 2.13 to 4.2619 mm, f/2.89 to 4.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.11  # no value depends on it

POSITIONS = {  # d2, d4, d6, d10
    1: (2.924, 0.617, 0.347, 0.884658),
    2: (1.922, 0.677, 1.044, 0.884658),
    3: (1.4, 0.749, 1.684, 0.884658),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.0280418, 0.0224581, -0.00583664, 0.000706179),
    2: (0.0, -0.057311, 0.0337406, -0.0284091, 0.0143394),
    3: (-0.334581, -0.0431923, -0.0145271, -0.00548452, -0.0488089),
    4: (2.070253, -0.0435529, 0.0478084, -0.0903417, 0.0280999),
    5: (0.0, -0.487796, 0.449262, -0.979384, 1.06765),
    6: (0.0, -0.380638, 0.600693, -0.745534, 0.683815),
}  # fmt: skip


def rows(d2, d4, d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (7.809, 0.47, 1.5247),  # 1
        (1.204, d2, None),
        (1.354, 1.0, 1.5247),
        (-2.63, d4, None),
        (9.92, 0.4, 1.607),  # 5
        (1.666, d6, None),
        (0.0, 0.55, 1.517),
        (0.0, 0.4, None),
        (0.0, 0.4, 1.517),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
