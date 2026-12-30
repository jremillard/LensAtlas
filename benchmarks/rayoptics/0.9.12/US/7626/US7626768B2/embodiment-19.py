"""Zoom lens, 7 elements, 7.21 to 20.56 mm, f/1.96 to 3.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d12, d14, d18
    1: (11.75, 7.65, 0.8, 0.504707),
    2: (5.24, 8.88, 3.67, 0.509334),
    3: (1.15, 12.56, 6.5, 0.529914),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000859718, -3.11014e-05, 8.29049e-07, -1.09284e-08, 6.5572e-11),
    2: (0.0, 0.000846466, -2.84513e-05, 1.03543e-07, 2.12528e-08, -3.12894e-10),
    7: (0.0, -0.000440865, -2.10515e-06, -5.98113e-09, 8.78276e-11, 0.0),
    8: (0.0, 0.000553958, -4.43099e-06, 1.66778e-07, 0.0, 0.0),
    13: (0.0, -0.00180421, -0.000184005, 2.14189e-05, -6.75424e-07, -1.04548e-08),
    14: (0.0, -0.00188435, -0.000108716, 1.36062e-05, -4.81727e-07, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (19.074, 1.07, 1.81474),  # 1
        (7.196, 3.33, None),
        (10.8, 1.41, 1.9068),
        (25.164, 1.44, None),
        (-10.203, 0.6, 1.72916),  # 5
        (-135.833, d6, None),
        (6.502, 2.59, 1.63246),
        (-19.202, 0.1, None),
        (9.505, 0.63, 1.92286),
        (5.644, 2.89, None),  # 10
        (-21.863, 1.26, 1.48749),
        (-7.726, d12, None),
        (-11.251, 0.86, 1.5247),
        (-20.216, d14, None),
        (0.0, 0.64, 1.54892),  # 15
        (0.0, 0.64, None),
        (0.0, 0.64, 1.5168),
        (0.0, d18, None),  # 18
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
