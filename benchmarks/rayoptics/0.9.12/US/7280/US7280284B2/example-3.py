"""US7280284B2/example-3: zoom lens, 18 elements, 7.1 to 13.7 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, d18, s18, d30
    1: (7.1, 4, 19.9, 16.7, 33.6),
    2: (9.6, 4, 10.2, 8.6, 40.4),
    3: (13.7, 4, 1.7, 1.1, 51.8),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    3: (-3.8916, 9.77e-06, -4.37e-08, 1.17e-10, -1.27e-13, 5.54e-17),
    4: (-0.8703, -5.31e-05, -3.19e-08, -4.6e-11, 9.59e-13, -1.8e-15),
    27: (0.0, -2.74e-05, 2.89e-07, -6.4e-09, 4.86e-11, 0.0),
    28: (0.0, 5.49e-05, 1.69e-07, -7.78e-09, 5.31e-11, 0.0),
}


def rows(d18, s18, d30):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.38, 4.0, (1.7859, 44.2)),  # 1
        (26.39, 8.3, None),
        (19.41, 4.0, (1.6935, 53.18)),
        (9.03, 11.6, None),
        (58.69, 2.7, (1.883, 40.76)),  # 5
        (22.88, 10.5, None),
        (-29.48, 2.0, (1.497, 81.54)),
        (-116.05, 0.2, None),
        (31.08, 8.5, (1.54814, 45.79)),
        (-53.55, 0.3, None),  # 10
        (48.04, 1.6, (1.497, 81.54)),
        (20.03, 1.8, None),
        (34.68, 7.8, (1.55715, 40.9)),
        (-19.04, 1.3, (1.883, 40.76)),
        (-52.67, 6.8, None),  # 15
        (-37.33, 1.2, (1.71628, 54.33)),
        (20.49, 2.4, (1.87753, 35.66)),
        (109.36, s18, None),
        (0.0, d18 - s18, None),  # 19: stop
        (13.86, 3.6, (1.51742, 52.43)),  # 20
        (60.31, 1.0, (1.883, 40.76)),
        (9.91, 4.9, (1.62004, 36.26)),
        (-813.03, 0.2, None),
        (29.64, 3.5, (1.497, 81.54)),
        (-22.01, 1.1, (1.717, 47.92)),  # 25
        (90.03, 0.2, None),
        (21.38, 4.9, (1.497, 81.54)),
        (-19.6, 0.2, None),
        (-24, 1.1, (1.883, 40.76)),
        (21.52, 5.2, (1.48749, 70.23)),  # 30
        (-15.06, d30, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
