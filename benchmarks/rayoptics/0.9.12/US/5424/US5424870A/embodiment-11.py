"""Zoom lens, 6 elements, 36.2 to 102 mm, f/3.5 to 6.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d12
    1: (4.5, 14.382, 6.413266),
    2: (14.486, 7.288, 21.358243),
    3: (29.763, 1.2, 37.973695),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 2.3954e-06, 1.2366e-08, 3.5834e-11),
    4: (0.0, -4.8116e-06, -5.9468e-09, -1.3985e-10),
    5: (0.0, -0.00031945, 1.2201e-06, 3.2705e-09),
    6: (0.0, -0.00020535, 1.6195e-06, 1.2981e-08),
    8: (0.0, 6.0593e-05, 4.1365e-07, -4.7138e-09),
    9: (0.0, 3.4683e-05, 3.68e-08, 7.4374e-10),
    11: (0.0, 2.4938e-05, -1.1414e-07, -1.56e-09),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (18.754, 1.5, 1.84666),  # 1
        (16.605, 1.489, None),
        (19.155, 3.35, 1.493),
        (57.022, d4, None),
        (-15.101, 1.532, 1.77551),  # 5
        (-32.869, 1.025, None),
        (-206.179, 3.7, 1.56883),
        (-10.704, d8, None),
        (-104.934, 2.695, 1.6815),
        (-68.743, 3.85, None),  # 10
        (-13.563, 1.799, 1.72),
        (-129.937, d12, None),  # 12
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
