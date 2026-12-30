"""Compact zoom lens for a small camera, 6 elements, 100 to 275 mm (scaled). RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (147.65, 37.25, 10.83957),
    2: (20.18, 173.59, 13.90982),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 6.9378e-07, 4.8263e-07, -6.2736e-10, -9.8347e-11, 1.3585e-12, -3.2037e-14, 4.713e-16, -2.0994e-18),
    2: (-0.0009, -5.3754e-07, 1.8091e-07, 9.2254e-10, 1.43e-10, -7.3938e-13, -1.3288e-13, 1.3059e-15, 1.8288e-18),
    6: (-0.0001, 0.0, -9.6071e-08, 0.0, 3.8198e-10, 0.0, -1.2292e-13, 0.0, 1.3759e-16),
    7: (0.0001, 0.0, 1.4916e-06, 0.0, 6.635e-10, 0.0, -5.3838e-13, 0.0, 8.354e-16),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-230.6, 14.86, 1.51),  # 1
        (69.8, 21.62, None),
        (105.0, 31.07, 1.81),
        (220.4, d4, None),
        (0.0, -7.91, None),  # 5
        (59.6, 39.37, 1.57),
        (-122.5, 3.86, None),
        (-572.8, 39.57, 1.86),
        (94.1, 19.3, 1.84),
        (70.3, d10, None),  # 10
        (190.4, 42.46, 1.51),
        (-260.9, 19.3, None),
        (0.0, 9.65, 1.52),
        (0.0, d14, None),  # 14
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
