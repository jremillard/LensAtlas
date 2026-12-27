"""US10031322B2/example-8: zoom lens, 8 elements, 5.8 to 14.499 mm, f/2.69 to 4.52. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d9, d15, d17
    1: (5.80001, 2.6926, 14.09978, 2.47558, 3.07729),
    2: (9.17026, 3.523, 8.00554, 7.50212, 4.13993),
    3: (14.49938, 4.5194, 2.48873, 3.24411, 13.92316),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.1308e-05, 2.3428e-07, -3.7916e-09, 7.2819e-11),
    11: (0.0, -1.696e-04, -1.0587e-06, 5.6885e-08, -2.0816e-10),
    19: (0.0, 2.9238e-04, -1.4179e-05, 6.7945e-07, -1.6439e-08),
}  # fmt: skip


def rows(d9, d15, d17):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (16.1825, 1.4, (1.8061, 40.92)),  # 1
        (7.3872, 3.5, None),
        (0.0, 6.5, (1.60311, 60.64)),
        (0.0, 6.0, (1.60311, 60.64)),
        (0.0, 0.795, None),  # 5
        (-27.1461, 0.8, (1.72916, 54.68)),
        (20.2982, 0.5273, None),
        (17.2255, 1.9, (1.84666, 23.78)),
        (90.2451, d9, None),
        (0.0, 0.8, None),  # 10: stop
        (17.0416, 1.9965, (1.56384, 60.67)),
        (-13.7245, 0.5, None),
        (5.5039, 3.7857, (1.48749, 70.23)),
        (-38.8943, 0.8, (1.69895, 30.13)),
        (4.2611, d15, None),  # 15
        (16.8715, 2.0, (1.48749, 70.23)),
        (96.4706, d17, None),
        (-60.1937, 2.0, (1.56384, 60.67)),
        (-11.5463, 1.0039, None),
        (0.0, 1.44, (1.54771, 62.84)),  # 20
        (0.0, 0.8, None),
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 1.0021, None),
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
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
