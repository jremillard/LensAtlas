"""US7933072B2/example-1: zoom lens, 12 elements, 36.25 to 87.01 mm, f/4.1 to 6.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d6, d8, d13, d22
    1: (36.25, 4.1, 10.38, 51.04, 9.19, 60.2),
    2: (65.26, 5, 14.49, 12.12, 3.72, 91.71),
    3: (87.01, 6.2, 10.13, 1.6, 2.63, 113.7),
}

ASPHERES = {  # surface: conic constant, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    4: (-1.000202, -7.8941048e-06, 3.4238341e-06, -1.0680428e-06, 7.9338412e-08, -2.3939406e-09, 2.4379184e-12, -2.6013593e-13, 2.8743648e-14, 2.105391e-15, 6.5510324e-17, -3.5588453e-21, -6.8550615e-19, 4.5405327e-21, 9.8592767e-22, 2.5138858e-23, -3.2548866e-24, 7.8715345e-26, -6.0628925e-28),
}  # fmt: skip


def rows(d6, d8, d13, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (127.609, 3.5, (1.72916, 54.7)),  # 1
        (31.787, 15.45, None),
        (0.0, 2.04, (1.5176, 63.5)),
        (35.019, 7.68, None),
        (67.431, 9.9, (1.883, 40.8)),  # 5
        (-163.829, d6, None),
        (-100.05, 1.66, (1.6968, 55.5)),
        (0.0, d8, None),
        (36.035, 11.3, (1.48749, 70.2)),
        (-41.022, 1.39, (1.834, 37.3)),  # 10
        (44.105, 9.13, (1.71736, 29.5)),
        (-149.464, 1.98, None),
        (0.0, d13, None),  # 13: stop
        (53.604, 3.95, (1.48749, 70.2)),
        (-144.409, 0.16, None),  # 15
        (30.802, 2.39, (1.883, 40.8)),
        (20.34, 1.12, None),
        (20.444, 16.42, (1.497, 81.6)),
        (-34.548, 1.0, (1.788, 47.4)),
        (34.548, 1.88, None),  # 20
        (-311.842, 2.0, (1.90366, 31.3)),
        (-60.125, d22, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
