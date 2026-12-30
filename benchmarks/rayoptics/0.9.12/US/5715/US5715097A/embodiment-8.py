"""Zoom lens, 9 elements, 25.5 to 49 mm, f/3.56 to 4.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d17, d19
    1: (22.06006, 3.47634, 0.76684, 40.3098),
    2: (10.1608, 3.47634, 11.09205, 40.3098),
    3: (1.03502, 3.47634, 26.30822, 40.3098),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.417, -7.3809e-10, 3.5998e-14, -4.7697e-12, 1.85e-14),
}  # fmt: skip


def rows(d6, d8, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (65.583, 3.0, 1.61272),  # 1
        (14.7276, 5.9347, None),
        (34.3336, 2.3751, 1.79668),
        (21.7024, 4.5, None),
        (22.1499, 4.0, 1.73037),  # 5
        (37.9191, d6, None),
        (111.6346, 1.6, 1.49782),
        (-41.5154, d8, None),
        (0.0, 0.1, None),
        (22.273, 5.0, 1.56013),  # 10
        (-58.8093, 0.9428, None),
        (-28.2525, 7.5428, 1.68893),
        (26.0002, 1.8333, None),
        (-59.9522, 2.8452, 1.59318),
        (-18.8095, 1.5, None),  # 15
        (-111.5881, 2.1302, 1.49782),
        (-43.4325, d17, None),
        (222.5824, 2.0, 1.5168),
        (1600.8694, d19, None),  # 19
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
