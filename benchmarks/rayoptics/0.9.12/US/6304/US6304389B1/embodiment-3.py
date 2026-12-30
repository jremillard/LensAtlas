"""Zoom lens, 9 elements, 1 to 3.559 mm, f/2.14 to 4.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d16, d20
    1: (4.45305, 0.55151, 0.589111),
    2: (1.60239, 2.15459, 0.589133),
    3: (0.4206, 4.51993, 0.589171),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0107998, -0.00144312, 0.000180087),
    18: (0.0, 0.0385952, -0.021645, 0.0094123),
}  # fmt: skip


def rows(d6, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (7.1958, 0.2203, 1.80411),  # 1
        (1.7074, 0.8474, None),
        (-9.4057, 0.1864, 1.80411),
        (2.9519, 0.1695, None),
        (3.1662, 0.5423, 1.84666),  # 5
        (-29.2772, d6, None),
        (0.0, 0.1695, None),
        (6.2712, 0.5084, 1.835),
        (-9.6191, 0.0339, None),
        (1.9296, 0.6779, 1.67003),  # 10
        (-4.1119, 0.7627, 1.84666),
        (1.5233, 0.2542, None),
        (6.7094, 0.4237, 1.6727),
        (-8.8116, 0.0339, None),
        (5.2908, 0.4237, 1.713),  # 15
        (12.3765, d16, None),
        (6.7793, 0.4237, 1.66547),
        (-5.7643, 0.1695, None),
        (0.0, 0.5661, 1.4585),
        (0.0, d20, None),  # 20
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
