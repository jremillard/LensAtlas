"""Zoom lens, 15 elements, 20.6 to 34.1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d19, d28
    1: (17.43, 2.33, 5.9, 39.595913),
    2: (7.2, 4.79, 3.44, 44.784058),
    3: (1.16, 7.31, 0.92, 50.126783),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.46544e-06, -7.56212e-10, 6.88622e-13, 2.33118e-15),
}  # fmt: skip


def rows(d8, d13, d19, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (64.5, 2.2, 1.7725),  # 1
        (21.539, 9.9, None),
        (1294.013, 3.2, 1.60342),
        (-159.024, 4.2, None),
        (-67.5, 1.6, 1.883),  # 5
        (42.369, 2.38, None),
        (51.078, 3.4, 1.84666),
        (-498.817, d8, None),
        (75.189, 1.2, 1.84666),
        (26.437, 4.65, 1.6516),  # 10
        (-47.049, 0.15, None),
        (26.461, 3.14, 1.6516),
        (118.673, d13, None),
        (0.0, 1.5, None),
        (-61.755, 1.1, 1.816),  # 15
        (51.081, 2.05, None),
        (-35.628, 1.1, 1.6968),
        (28.535, 4.1, 1.80518),
        (-53.18, d19, None),
        (65.876, 3.0, 1.51633),  # 20
        (-104.732, 0.77, None),
        (70.547, 2.0, 1.76182),
        (35.224, 2.05, None),
        (-11575.391, 3.8, 1.6968),
        (-39.033, 0.2, None),  # 25
        (644.139, 7.5, 1.6516),
        (-17.955, 1.4, 1.84666),
        (-49.807, d28, None),  # 28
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
