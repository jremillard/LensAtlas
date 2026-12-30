"""Zoom lens, 10 elements, 36.001 to 102.003 mm, f/2.61 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d18
    1: (24.042, 7.175407),
    2: (9.461, 17.53275),
    3: (0.8, 34.96637),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.846484, -1.12322e-05, -4.84492e-08, -2.69408e-10, 2.51257e-13),
    16: (0.265859, 1.88387e-05, 5.64907e-07, -7.33958e-09, 5.52681e-11),
}  # fmt: skip


def rows(d4, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-77.523, 1.2, 1.883),  # 1
        (31.489, 1.047, None),
        (33.625, 4.798, 1.84666),
        (190.541, d4, None),
        (19.146, 7.762, 1.617),  # 5
        (-68285.929, 0.1, None),
        (24.454, 3.766, 1.59181),
        (-185.395, 1.029, None),
        (-57.432, 1.018, 1.8503),
        (23.155, 8.052, 1.51728),  # 10
        (-27.941, 1.021, None),
        (0.0, 1.218, None),
        (-51.024, 9.554, 1.63636),
        (-10.613, 1.0, 1.883),
        (-47.608, 7.405, None),  # 15
        (-13.103, 1.2, 1.755),
        (248.312, 4.152, 1.84666),
        (-39.79, d18, None),  # 18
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
