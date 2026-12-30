"""Zoom lens, 7 elements, 29.02 to 53.91 mm, f/4.63 to 7.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (7.17, 10.07494),
    2: (2.94, 31.52129),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.42332047, 7.7553659e-05, 2.2604618e-06, -3.9610842e-08, -9.4979943e-10),
    2: (0.0007357, 0.00035121499, 5.0522535e-06, 4.3382877e-08, -1.5649e-09),
    9: (-0.10694409, 0.00018984713, 2.5882822e-06, -6.2083803e-08, 5.8822874e-10),
    10: (-0.00316279, 2.5735711e-05, 7.495504e-07, -8.0105852e-09, 3.2724826e-10),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-22.793, 1.42, 1.805),  # 1
        (204.891, 0.42, None),
        (57.284, 1.1, 1.80029),
        (24.752, 2.39, 1.485),
        (-28.25, 1.71, None),  # 5
        (50.0, 2.96, 1.55),
        (-10.014, 0.8, None),
        (0.0, d8, None),
        (-61.731, 1.8, 1.4902),
        (-973.41, 0.4, None),  # 10
        (-7836.991, 1.85, 1.61018),
        (-37.179, 3.27, None),
        (-7.584, 1.1, 1.805),
        (-25.266, d14, None),  # 14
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
print(json.dumps(out))
