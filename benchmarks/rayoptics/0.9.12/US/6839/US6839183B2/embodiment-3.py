"""Wide zoom lens for a digital camera, 4.33-10.2 mm, f/2.40, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d15, d17, d19
    1: (13.7, 1.45, 3.107, 0.9998893),
    2: (6.31, 4.76, 2.908, 0.9998084),
    3: (1.43, 9.54, 2.759, 1.000129),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.00102022, -3.93818e-05, 1.97916e-06, -1.53007e-07, -4.44419e-09, 7.31585e-10, -2.6246e-11, 1.9261e-13),
    8: (0.0, -0.000224405, -8.90364e-06, 4.63818e-07, -2.3746e-08, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.000553413, 4.41225e-05, -3.6529e-06, 2.40663e-07, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, -0.000220885, 1.16366e-05, -8.37756e-07, 3.42795e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (38.947, 1.0, 1.7725),  # 1
        (7.115, 1.24, None),
        (14.097, 1.01, 1.7433),
        (5.017, 1.39, None),
        (9.458, 2.38, 1.72825),  # 5
        (0.0, d6, None),
        (0.0, 1.0, None),
        (5.313, 2.75, 1.72342),
        (-16.434, 0.3, None),
        (-11.973, 0.8, 1.80518),  # 10
        (4.989, 0.45, None),
        (7.515, 1.6, 1.58913),
        (20.251, 0.1, None),
        (13.893, 1.86, 1.48749),
        (-11.395, d15, None),  # 15
        (12.322, 1.65, 1.48749),
        (83.54, d17, None),
        (0.0, 3.25, 1.5168),
        (0.0, d19, None),  # 19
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
