"""Zoom lens, 11 elements, 24.7 to 101.901 mm, f/3.59 to 5.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d17, d20
    1: (58.653, 2.5, 17.097, 38.093282),
    2: (19.0236, 7.1476, 8.6575, 57.460081),
    3: (2.0, 7.8945, 2.0, 108.029787),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.119e-06, 3.738e-09, -8.468e-12, 1.897e-14),
    7: (0.0, -3.464e-06, -2.286e-09, 6.15e-12, -3.735e-15),
    18: (0.0, -7.748e-06, -1.29e-09, -1.497e-10, 4.915e-13),
}  # fmt: skip


def rows(d6, d11, d17, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (104.2235, 2.0, 1.80411),  # 1
        (25.8606, 10.1, None),
        (-216.8961, 2.0, 1.48749),
        (48.2166, 0.15, None),
        (37.4402, 4.3, 1.86074),  # 5
        (71.0656, d6, None),
        (35.189, 5.2, 1.48749),
        (-59.4696, 0.1, None),
        (35.2772, 5.5, 1.48749),
        (-42.1373, 1.1, 1.86074),  # 10
        (-158.5682, d11, None),
        (0.0, 1.5, None),
        (-147.4506, 2.8, 1.86074),
        (-32.0581, 1.0, 1.54814),
        (49.9889, 1.4, None),  # 15
        (-104.5431, 1.1, 1.80411),
        (104.5446, d17, None),
        (844.4847, 1.2, 1.86074),
        (54.0396, 4.3, 1.76684),
        (-54.0396, d20, None),  # 20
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
