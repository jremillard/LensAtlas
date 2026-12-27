"""US12809137B2/example-1: zoom lens, 9 elements, 14.65 to 26.38 mm, f/5.15 to 6.59. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d9, d16, d18
    1: (14.65, 5.15, 23.87, 8.81, 20.66),
    2: (20.72, 5.97, 10.7, 12.75, 23.74),
    3: (26.38, 6.59, 2.52, 12.76, 29.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -4.0349758e-05, -8.4465208e-08, 3.3396531e-09, -2.2208075e-11),
    6: (0.0, -8.5452165e-05, 3.7294703e-06, -2.6378718e-08, 6.3253528e-11),
    7: (0.0, -6.020806e-05, 3.6012803e-06, -2.492283e-08, 4.9413143e-11),
    17: (0.0, -2.1555952e-04, 1.3739246e-06, -2.056414e-07, 6.9480074e-10),
    18: (0.0, -5.6523145e-05, 4.8666335e-07, -6.9913046e-08, -1.6107487e-11),
}  # fmt: skip


def rows(d9, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (225.6446, 3.0, (1.48749, 70.24)),  # 1
        (-204.712, 0.05, None),
        (156.7462, 1.0001, (1.755, 52.32)),
        (13.1971, 0.1, (1.51876, 54.04)),
        (12.4255, 6.1714, None),  # 5
        (-88.0876, 0.6231, (1.53409, 55.87)),
        (97.9671, 3.2678, None),
        (26.5916, 2.5, (1.80518, 25.42)),
        (78.8988, d9, None),
        (34.2076, 2.5, (1.755, 52.32)),  # 10
        (-43.7324, 2.3426, None),
        (0.0, 0.05, None),  # 12: stop
        (16.4283, 1.5639, (1.43875, 94.66)),
        (-52.2578, 1.8051, None),
        (-32.2346, 0.4954, (1.84666, 23.78)),  # 15
        (37.4243, d16, None),
        (-16.5693, 2.6591, (1.53409, 55.87)),
        (-11.1108, d18, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
