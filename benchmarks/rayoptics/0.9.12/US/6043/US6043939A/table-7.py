"""Zoom lens, 9 elements, 23.83 to 87.32 mm, f/5.7 to 9.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d19
    1: (3.25, 8.5, 3.172242),
    2: (14.08, 1.6, 39.718561),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.004197, -8.273031e-05, -2.718273e-07, -4.449231e-09, -3.09385e-11),
    15: (-0.2709074, 5.020327e-05, 3.850547e-07, 7.653821e-09, 6.114085e-11),
    16: (-1.4018526, 3.046138e-05, 3.287957e-08, -4.369362e-09, -6.376424e-11),
    17: (0.2510331, -2.863407e-05, -1.15707e-07, -1.121402e-09, -8.940307e-11),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (34.447, 5.52, 1.69994),  # 1
        (496.42, 2.34, None),
        (-38.298, 1.11, 1.834),
        (109.725, 0.1, None),
        (11.352, 1.0, 1.5181),  # 5
        (20.873, d6, None),
        (0.0, 0.18, None),
        (-16.59, 1.0, 1.834),
        (-26.528, 0.38, None),
        (12.049, 4.36, 1.48749),  # 10
        (-41.066, 0.11, None),
        (-201.639, 1.0, 1.834),
        (49.54, 0.86, None),
        (53.517, 1.76, 1.73923),
        (-22.517, d15, None),  # 15
        (-8.204, 1.0, 1.49023),
        (-14.161, 0.1, None),
        (-12.11, 1.0, 1.69742),
        (-216.911, d19, None),  # 19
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
