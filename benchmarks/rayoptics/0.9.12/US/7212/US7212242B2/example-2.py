"""Zoom lens, 5 elements, 5.23086 to 16.19444 mm, f/2.4099 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (18.04672, 2.7924, 3.169),
    2: (7.98753, 9.2, 1.86959),
    3: (1.45849, 16.71529, 1.81786),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00051669, -7.715e-06, 1.6525e-07, -1.2782e-08),
    6: (0.0, -0.00021967, -1.5855e-05, 7.1172e-07, -4.6968e-08),
    9: (0.0, 0.0017941, 3.4075e-05, 1.1892e-05, -6.1232e-07),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (1148.3249, 1.2, 1.8061),  # 1
        (6.1717, 3.776, None),
        (15.4134, 1.5933, 1.84666),
        (70.9107, d4, None),
        (0.0, 0.8, None),  # 5
        (6.0352, 5.2334, 1.72916),
        (-13.5021, 0.1639, None),
        (-69.412, 0.8, 1.84666),
        (6.8167, d9, None),
        (34.9998, 1.5217, 1.72916),  # 10
        (-32.6791, d11, None),
        (0.0, 1.44, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.0, None),  # 15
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
