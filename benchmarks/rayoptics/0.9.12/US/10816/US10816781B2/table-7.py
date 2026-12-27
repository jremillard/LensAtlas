"""US10816781B2/table-7: zoom lens, 16 elements, 4.43 to 297.466 mm, f/2.61 to 5.86. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d7, d15, d23, d26, d29, d33
    1: (4.43, 2.60507, 0.75, 49.83252, 2.84198, 8.01801, 5.53948, 0.391652),
    2: (35.716, 4.87201, 53.27134, 21.1673, 6.26878, 26.71375, 1.0, 0.413306),
    3: (297.466, 5.85857, 81.00337, 1.0, 18.8277, 20.84323, 0.30769, 0.456721),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-0.2213, -4.4127e-05, 2.5417e-07, 6.1315e-09, 0.0),
    18: (0.0, 1.2195e-04, -4.0857e-08, 7.2014e-09, -6.1745e-11),
    27: (-35.1326, 1.0673e-04, -3.2846e-06, 5.1727e-08, 0.0),
}  # fmt: skip


def rows(d7, d15, d23, d26, d29, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (208.3815, 2.3, (1.8044, 39.61)),  # 1
        (71.5047, 7.7255, (1.437, 95.1)),
        (-765.8864, 0.1, None),
        (74.8004, 6.0964, (1.4978, 82.57)),
        (465.0253, 0.1, None),  # 5
        (86.8705, 5.2, (1.4978, 82.57)),
        (390.6162, d7, None),
        (101.8391, 1.0, (1.788, 47.35)),
        (13.95, 5.7, None),
        (-26.162, 0.8, (1.8348, 42.73)),  # 10
        (19.4555, 0.1, None),
        (19.0787, 3.2308, (1.9229, 20.88)),
        (-66.5101, 1.1878, None),
        (-17.6024, 0.7, (1.6968, 55.52)),
        (-108.509, d15, None),  # 15
        (0.0, 0.1, None),  # 16: stop
        (10.401, 3.15, (1.5533, 71.68)),
        (-28.5808, 2.0669, None),
        (-293.1983, 1.0, (1.883, 40.66)),
        (10.3933, 1.5, None),  # 20
        (16.1238, 1.0, (1.7859, 44.17)),
        (34.1322, 3.0, (1.4978, 82.57)),
        (-14.4033, d23, None),
        (743.7882, 1.5, (1.5317, 48.78)),
        (8.1699, 1.0, (1.4978, 82.57)),  # 25
        (16.675, d26, None),
        (28.4599, 2.0005, (1.5891, 61.25)),
        (-20.0, 0.5, (1.7174, 29.57)),
        (-31.8276, d29, None),
        (0.0, 0.21, (1.5168, 63.88)),  # 30
        (0.0, 0.85, None),
        (0.0, 0.5, (1.5168, 63.88)),
        (0.0, d33, None),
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
