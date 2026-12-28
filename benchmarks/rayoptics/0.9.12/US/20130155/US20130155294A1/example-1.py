"""US20130155294A1/example-1: zoom lens, 16 elements, 18.56 to 130.89 mm, f/3.61 to 5.79. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d14, d20, d28
    1: (18.56, 3.61, 2.02, 21.83, 8, 38.5324),
    2: (50.01, 4.43, 24.48, 9.26, 3.15, 59.3948),
    3: (130.89, 5.79, 42.45, 1.4, 1, 83.6012),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    6: (1.0, 1.728e-05, -1.468e-08, -4.855e-11, 7.204e-13, 0.0),
    23: (-3.15, -4.01e-05, -8.455e-08, -8.174e-10, 5.619e-12, -2.246e-14),
}  # fmt: skip


def rows(d5, d14, d20, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (133.241, 1.3, (1.84666, 23.78)),  # 1
        (61.395, 6.94, (1.72916, 54.67)),
        (732.741, 0.1, None),
        (63.071, 4.0, (1.7725, 49.62)),
        (175.58, d5, None),  # 5
        (98.407, 0.15, (1.5342, 41.73)),
        (60, 0.9, (1.83481, 42.72)),
        (14.443, 6.07, None),
        (-29.082, 0.9, (1.7725, 49.62)),
        (51.963, 0.25, None),  # 10
        (35.964, 4.74, (1.84666, 23.78)),
        (-35.964, 1.73, None),
        (-19.265, 0.9, (1.7725, 49.62)),
        (-52.037, d14, None),
        (0.0, 1.0, None),  # 15: stop
        (28.265, 1.3, (1.83481, 42.72)),
        (18.569, 4.77, (1.56384, 60.83)),
        (-53.766, 1.02, None),
        (-23.678, 0.9, (1.83481, 42.72)),
        (-39.467, d20, None),  # 20
        (20.064, 7.0, (1.497, 81.61)),
        (-38.092, 1.3, None),
        (43.493, 0.15, (1.5342, 41.73)),
        (68.034, 0.9, (1.834, 37.34)),
        (22.16, 4.12, None),  # 25
        (104.165, 1.72, (1.51742, 52.15)),
        (21.556, 6.0, (1.48749, 70.44)),
        (-68.385, d28, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
