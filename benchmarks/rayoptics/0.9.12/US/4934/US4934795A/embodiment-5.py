"""Zoom lens, 12 elements, 9.22 to 53.48 mm, f/1.43 to 1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d10, d12, d23
    1: (1.495, 15.932, 10.069, 3.212071),
    2: (13.816, 12.465, 1.215, 3.195125),
    3: (19.413, 2.495, 5.588, 3.147549),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.009556, -8.069293e-05, -1.065725e-06, 0.0, 0.0),
    16: (-1.549277, -0.0001171127, 1.41382e-06, -1.26009e-08, 9.930528e-11),
}  # fmt: skip


def rows(d5, d10, d12, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (54.3724, 0.9, 1.805),  # 1
        (26.7134, 6.909, 1.516),
        (-339.941, 0.1, None),
        (26.3356, 4.855, 1.691),
        (137.475, d5, None),  # 5
        (-247.601, 0.9, 1.492),
        (7.2938, 3.519, None),
        (-11.8136, 0.9, 1.516),
        (8.37217, 2.989, 1.59),
        (70.8975, d10, None),  # 10
        (63.1187, 3.0, 1.492),
        (-28.8454, d12, None),
        (0.0, 3.431, None),
        (13.4946, 9.964, 1.516),
        (-19.2823, 1.0, None),  # 15
        (-12.658, 3.172, 1.59),
        (10.9714, 1.112, None),
        (14.3087, 6.007, 1.492),
        (-20.0016, 0.5, None),
        (21.5406, 4.5, 1.492),  # 20
        (-81.722, 5.0, None),
        (0.0, 7.5, 1.516),
        (0.0, d23, None),  # 23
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
