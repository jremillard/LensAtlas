"""Projection zoom lens, 14 elements, 13 to 19.6 mm, f/2.55 to 3.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.65  # no value depends on it

POSITIONS = {  # d6, d13, d17, d20, d27
    1: (7.07, 14.03, 11.32, 1.08, 32.097),
    2: (9.41, 5.91, 10.3, 1.91, 37.989),
    3: (9.41, 0.8, 8.06, 2.87, 44.349),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 7.416e-05, -1.5267e-07, 2.4149e-10, -4.156e-14, -4.4089e-16, 7.4596e-19, -5.3286e-22),
    4: (0.0, 6.942e-05, -8.6568e-08, -1.1318e-10, 7.3276e-13, 6.6358e-16, -6.2146e-18, 6.4916e-21),
    26: (0.0, 3.2161e-07, -2.9004e-08, 1.3655e-09, -5.0207e-12, 0.0, 0.0, 0.0),
    27: (0.0, 2.234e-05, 6.3343e-08, 8.9989e-11, 3.0536e-12, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d17, d20, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (47.619, 2.3, 1.834),  # 1
        (26.561, 6.97, None),
        (-56.434, 4.0, 1.53159),
        (-122.828, 3.75, None),
        (96.207, 2.0, 1.84666),  # 5
        (27.03, d6, None),
        (47.758, 7.41, 1.74077),
        (-48.276, 0.37, None),
        (-80.029, 1.5, 1.497),
        (19.29, 6.73, None),  # 10
        (-43.652, 6.0, 1.64769),
        (-16.964, 1.8, 1.7725),
        (-74.271, d13, None),
        (89.328, 6.0, 1.6935),
        (-173.557, 0.3, None),  # 15
        (37.478, 5.7, 1.6935),
        (95.951, d17, None),
        (19.081, 5.75, 1.497),
        (-122.064, 0.3, None),
        (0.0, d20, None),  # 20
        (226.979, 1.5, 1.834),
        (11.328, 4.52, 1.48749),
        (-146.917, 2.69, None),
        (-14.356, 1.6, 1.8061),
        (-24.687, 0.3, None),  # 25
        (80.889, 4.6, 1.48749),
        (-16.897, d27, None),
        (0.0, 1.0, 1.5168),
        (0.0, 0.0, None),  # 29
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
