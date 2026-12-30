"""Zoom lens, 11 elements, 39.14 to 184.96 mm, f/3.88 to 11.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d9, d15, d21
    1: (1.52, 3.1879, 4.4121, 19.4714, 7.977869),
    2: (13.6352, 4.4593, 3.1407, 11.429, 29.077368),
    3: (22.0308, 5.5276, 2.0724, 6.9182, 53.542454),
    4: (28.3806, 6.3333, 1.2667, 3.9639, 77.696217),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, 2.4652e-05, 6.3844e-08, -5.8082e-10),
}  # fmt: skip


def rows(d3, d7, d9, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (69.1339, 4.307, 1.48749),  # 1
        (-41.1481, 1.393, 1.84666),
        (-68.2191, d3, None),
        (-47.9179, 1.013, 1.835),
        (21.56, 0.887, None),  # 5
        (19.7334, 3.42, 1.76182),
        (-74.3293, d7, None),
        (-21.2735, 1.013, 1.6516),
        (190.949, d9, None),
        (0.0, 1.773, None),  # 10
        (37.1797, 3.8, 1.48749),
        (-14.3026, 1.013, 1.84666),
        (-25.2207, 0.633, None),
        (59.8053, 2.533, 1.5145),
        (-25.4068, d15, None),  # 15
        (-128.2557, 3.42, 1.7552),
        (-27.1041, 0.613, None),
        (-55.9699, 1.267, 1.8042),
        (126.6667, 6.623, None),
        (-15.1206, 1.52, 1.8042),  # 20
        (-67.9965, d21, None),  # 21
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
