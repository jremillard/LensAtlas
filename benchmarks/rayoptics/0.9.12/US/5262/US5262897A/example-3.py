"""Zoom lens, 10 elements, 29.1 to 102.5 mm, f/3.5 to 6.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17, d19
    1: (49.997, 1.741, 8.99564),
    2: (18.864, 14.072, 10.151169),
    3: (1.098, 37.159, 15.225823),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -9.2778e-06, -2.6616e-08, -1.9373e-10),
}  # fmt: skip


def rows(d6, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (148.1478, 1.804, 1.834),  # 1
        (32.5257, 6.0005, None),
        (100.2553, 1.6164, 1.834),
        (39.7545, 3.0004, None),
        (37.5499, 6.0005, 1.84666),  # 5
        (123.3795, d6, None),
        (21.6039, 5.5009, 1.56883),
        (-49.604, 1.8, 1.84666),
        (-95.0738, 1.0, None),
        (0.0, 1.0, None),  # 10
        (25.8921, 5.7859, 1.49782),
        (-30.7152, 1.5, 1.834),
        (42.6611, 8.1819, None),
        (458.1502, 5.4035, 1.5927),
        (-34.066, 9.8173, None),  # 15
        (-12.8529, 1.0, 1.7859),
        (-45.3334, d17, None),
        (4337.1321, 6.0, 1.63636),
        (-61.5087, d19, None),  # 19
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
