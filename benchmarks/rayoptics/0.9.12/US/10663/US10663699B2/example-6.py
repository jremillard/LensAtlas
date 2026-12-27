"""US10663699B2/example-6: zoom lens, 24 elements, 8.088 to 186.983 mm, f/1.87 to 2.96. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28

POSITIONS = {  # focal length, F-number, d12, d14, d24, d27
    1: (8.088, 1.87, 0.963, 0.549, 51.067, 12.027),
    2: (101.822, 1.94, 44.816, 7.025, 1.915, 10.85),
    3: (186.983, 2.96, 49.512, 6.349, 7.628, 1.118),
}

ASPHERES = {  # surface: K, A4, A5, ... A20
    13: (-0.10240929, -2.8175867e-06, -4.8487975e-08, 3.0889073e-09, 2.0801222e-11, -2.2110179e-12, -1.0371658e-13, -3.4620946e-15, 3.3341856e-16, -7.0060983e-17, -7.7664213e-19, -1.0823228e-19, 2.245134e-21, 2.5700471e-21, -5.2432609e-23, 4.8633976e-24, 3.745283e-25, -4.9072349e-26),
    15: (-0.09527442, 6.7870891e-06, -2.4362617e-07, -3.4386841e-09, -3.3227596e-10, 1.7041488e-11, 2.5546848e-12, 8.5365067e-14, -5.8678798e-15, -7.9711464e-16, -6.9871746e-17, 2.466196e-18, -1.1139937e-19, 2.2045464e-20, 1.6250948e-21, -2.5671282e-22, 5.4652291e-24, 2.4361491e-25),
    30: (0.0017285, 1.0046015e-06, -1.7120053e-08, 5.6539837e-10, 5.782318e-11, -1.3611764e-12, -7.6347437e-14, -1.0812178e-15, 1.1327507e-17, 3.9246265e-18, 1.3353219e-19, 4.4493894e-21, -1.9544988e-22, -7.2837545e-23, 6.769795e-24, -8.2608742e-25, 5.7651866e-26, -9.7983384e-28),
}  # fmt: skip


def rows(d12, d14, d24, d27):
    """Surfaces 1 to 48: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-135.77436, 2.0, (1.8061, 33.27)),  # 1
        (205.74615, 3.0, None),
        (379.47809, 11.16, (1.43387, 95.18)),
        (-131.37026, 3.25, None),
        (400.76344, 9.068, (1.43387, 95.18)),  # 5
        (-174.4487, 8.438, None),
        (137.14615, 8.0, (1.43387, 95.18)),
        (-1033.88036, 0.12, None),
        (150.65419, 7.75, (1.55032, 75.5)),
        (-530.25276, 0.589, None),  # 10
        (61.46305, 4.641, (1.76385, 48.49)),
        (93.8587, d12, None),
        (70.16218, 2.621, (1.53996, 59.46)),
        (-25227.04339, d14, None),
        (247.20384, 0.85, (2.001, 29.13)),  # 15
        (15.28487, 5.0, None),
        (-43.05644, 0.8, (1.9165, 31.6)),
        (57.15188, 1.375, None),
        (-587.67113, 7.0, (1.89286, 20.36)),
        (-13.15783, 0.81, (1.8919, 37.13)),  # 20
        (-356.36069, 0.12, None),
        (40.37086, 3.76, (1.57135, 52.95)),
        (-46.49734, 0.8, (1.8485, 43.79)),
        (-86.77868, d24, None),
        (-30.92061, 0.785, (1.90525, 35.04)),  # 25
        (62.53102, 2.0, (1.95906, 17.47)),
        (-163.66892, d27, None),
        (0.0, 1.5, None),  # 28: stop
        (217.27997, 4.238, (1.76385, 48.49)),
        (-44.0412, 1.598, None),  # 30
        (64.58901, 6.26, (1.51633, 64.14)),
        (-35.44789, 1.2, (1.8485, 43.79)),
        (-437.19996, 34.745, None),
        (91.87208, 5.0, (1.57099, 50.8)),
        (-50.56901, 0.83, None),  # 35
        (37.34478, 5.01, (1.48749, 70.24)),
        (-70.3169, 0.8, (1.8919, 37.13)),
        (33.63247, 1.839, None),
        (67.33401, 5.947, (1.51633, 64.14)),
        (-21.17413, 0.8, (1.834, 37.21)),  # 40
        (-80.48162, 4.637, None),
        (130.65948, 4.186, (1.51633, 64.14)),
        (-37.56211, 0.2, None),
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, 5.778, None),  # 45
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 4.553, None),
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
