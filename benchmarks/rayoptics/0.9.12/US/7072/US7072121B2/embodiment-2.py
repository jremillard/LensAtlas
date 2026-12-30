"""Zoom lens, 3 elements, 1.95 to 3.86 mm, f/2.9 to 4.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.099  # no value depends on it

POSITIONS = {  # d2, d4, d6, d10
    1: (2.86, 0.54, 1.187, 0.645866),
    2: (1.832, 0.639, 1.854, 0.645866),
    3: (1.33, 0.784, 2.269, 0.645866),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.014383, -0.00560565, 0.00334813, -0.000681595),
    3: (0.0, -0.053426, -0.0223452, -0.0343808, -0.0161967),
    4: (0.0, 0.00218562, -0.0407056, 0.016592, -0.0257194),
    5: (0.0, -0.0682872, 0.0783944, -0.231453, 0.22658),
    6: (0.0, 0.0595043, 0.01410757, 0.243152, -0.20321),
}  # fmt: skip


def rows(d2, d4, d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (44.986, 0.45, 1.5247),  # 1
        (1.275, d2, None),
        (1.51, 1.0, 1.5247),
        (-2.064, d4, None),
        (-9.488, 0.45, 1.607),  # 5
        (3.287, d6, None),
        (0.0, 0.3, 1.517),
        (0.0, 0.2, None),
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["bf_3"] = focus(lens)
print(json.dumps(out))
