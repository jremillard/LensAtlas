"""Wide-angle zoom lens for a compact camera, 7 elements, 29 to 83.2 mm, f/5.7 to 10.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (12.91281, 6.6402),
    2: (6.28188, 27.3654),
    3: (2.01974, 65.6456),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 9.7729e-05, -4.1226e-08, 1.0008e-08),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-17.1295, 3.3221, 1.8044),  # 1
        (92.5269, 0.3838, None),
        (139.1984, 2.3, 1.52542),
        (-269.2381, 0.7424, None),
        (64.5219, 2.2918, 1.48749),  # 5
        (-25.9828, 1.0228, None),
        (29.1531, 5.3882, 1.51633),
        (-16.1758, 1.0, None),
        (0.0, d9, None),
        (498.4803, 1.3, 1.71999),  # 10
        (33.0024, 0.5, None),
        (58.386, 3.0384, 1.51742),
        (-43.6164, 4.7739, None),
        (-13.7242, 1.8, 1.71999),
        (-82.1496, d15, None),  # 15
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
