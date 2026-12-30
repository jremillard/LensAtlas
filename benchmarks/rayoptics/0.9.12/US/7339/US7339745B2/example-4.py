"""Zoom lens, 6 elements, 6.27 to 18.26 mm, f/3.39 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (12.37, 2.75, 3.59),
    2: (5.07, 2.64, 6.53),
    3: (0.63, 2.71, 11.08),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000308658, -1.76184e-05, 4.9315e-07, -4.70815e-08),
    6: (-0.273, -0.000417703, 1.73031e-05, -4.52094e-06, 2.69291e-07),
    11: (0.0, -0.00101531, -0.000181385, 1.37151e-05, 1.33887e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (35.218, 1.0, 1.883),  # 1
        (5.195, 1.6, None),
        (7.658, 1.57, 1.83297),
        (16.048, d4, None),
        (0.0, 0.0, None),  # 5
        (3.663, 2.05, 1.68754),
        (-31.727, 0.5, 1.77797),
        (3.415, 0.41, None),
        (6.275, 1.49, 1.73261),
        (-13.793, d10, None),  # 10
        (-8.238, 1.0, 1.66701),
        (-51.089, d12, None),
        (0.0, 0.84, 1.53996),
        (0.0, 0.26, None),
        (0.0, 0.49, 1.51633),  # 15
        (0.0, 0.59, None),  # 16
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
