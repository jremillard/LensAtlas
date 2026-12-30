"""Zoom lens, 6 elements, 39.14 to 121.37 mm, f/5.1 to 10.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (3.346, 16.592, 8.500607),
    2: (11.676, 8.07, 33.169979),
    3: (18.391, 2.395, 77.061253),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.17499, -3.35963e-06, -4.2207e-08, 3.81779e-10, -3.85675e-12),
    7: (-1.38792, 6.65074e-07, 1.84431e-06, -8.77544e-08, 1.86468e-09),
    9: (-0.24045, 4.74892e-05, -1.46334e-06, 8.03472e-08, -1.64987e-09),
    11: (-0.48159, -4.72363e-05, 9.95298e-08, -1.01462e-09, 2.78749e-12),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (23.844, 4.988, 1.84666),  # 1
        (16.763, 0.1, None),
        (11.975, 3.019, 1.51742),
        (20.687, d4, None),
        (0.0, 1.63, None),  # 5
        (-10.836, 3.061, 1.834),
        (-18.768, 0.1, None),
        (37.205, 3.362, 1.48749),
        (-11.718, d9, None),
        (-24.468, 3.497, 1.68893),  # 10
        (-17.624, 0.8, None),
        (-14.815, 1.6, 1.62041),
        (171.662, d13, None),  # 13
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
