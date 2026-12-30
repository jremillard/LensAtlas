"""Projection zoom lens, 15 elements, 22.48 to 46.74 mm, f/1.99 to 2.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15, d20, d25
    1: (31.085, 23.153, 8.132, 14.894, 1.0, 0.8),
    2: (4.78, 1.0, 28.969, 4.134, 15.0, 24.973),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-0.87, -3.423103e-05, 2.897891e-08, -1.758485e-11, 7.938707e-15, -3.788005e-18, -6.154406e-21, 1.423144e-24, 1.47032e-26, -1.411216e-29),
    4: (-0.932, -4.150408e-05, 3.970822e-08, -3.092392e-11, 1.54935e-14, -4.075415e-18, -2.308131e-21, -3.64693e-24, -3.677325e-26, 3.708854e-29),
    16: (1.811, 2.882926e-06, 1.67427e-08, 2.880551e-10, -4.739456e-12, 4.665867e-14, -1.367595e-16, 9.456856e-29, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d15, d20, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (75.292, 2.197, 1.6027),  # 1
        (32.237, 1.206, None),
        (16.001, 3.0, 1.535),
        (12.528, 19.868, None),
        (-91.311, 2.0, 1.497),  # 5
        (124.539, d6, None),
        (281.199, 3.579, 1.6053),
        (-381.374, 0.8, None),
        (92.486, 11.392, 1.7512),
        (-46.958, 1.2, 1.7933),  # 10
        (-137.134, d11, None),
        (45.232, 7.554, 1.497),
        (-212.664, d13, None),
        (-67.914, 1.5, 1.5414),
        (39.754, d15, None),  # 15
        (-25.577, 1.4, 1.5831),
        (-46.244, 0.504, None),
        (362.587, 1.2, 1.7471),
        (57.584, 6.431, 1.497),
        (-23.641, d20, None),  # 20
        (-38.886, 1.2, 1.7617),
        (48.334, 5.499, 1.497),
        (-142.394, 0.5, None),
        (143.115, 7.43, 1.7588),
        (-41.803, d25, None),  # 25
        (54.108, 6.143, 1.497),
        (-575.52, 5.1, None),
        (0.0, 35.54, 1.5168),
        (0.0, 10.36, None),  # 29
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
