"""Zoom lens, 9 elements, 23.58 to 91 mm, f/5.7 to 9.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d19
    1: (1.807, 7.449, 4.240066),
    2: (7.758, 1.498, 49.919391),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0071121, -5.728295e-05, -3.671467e-07, -3.56737e-09, -3.950692e-11),
    15: (-0.4712156, 7.899837e-05, 4.097778e-07, 4.680953e-09, 5.80968e-11),
    16: (-2.016755, 5.669092e-05, 6.456437e-07, 2.976102e-09, 2.006505e-11),
    17: (0.8005471, -6.358267e-06, -5.801036e-07, -8.519794e-10, 4.723598e-11),
}  # fmt: skip


def rows(d7, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (24.737, 1.81, 1.61713),  # 1
        (-78.544, 0.43, None),
        (-26.535, 1.2, 1.83399),
        (20.14, 0.1, None),
        (10.349, 2.55, 1.48749),  # 5
        (-111.277, 2.0, None),
        (0.0, d7, None),
        (-6.934, 1.0, 1.49313),
        (-10.401, 0.1, None),
        (16.401, 2.0, 1.48749),  # 10
        (-18.972, 0.1, None),
        (27.953, 1.0, 1.834),
        (16.489, 0.7, None),
        (646.702, 1.74, 1.66772),
        (-15.366, d15, None),  # 15
        (-10.322, 1.4, 1.49023),
        (-15.072, 1.56, None),
        (-9.548, 1.3, 1.63761),
        (0.0, d19, None),  # 19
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
