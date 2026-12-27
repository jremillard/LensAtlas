"""US7489449B2/table-5: zoom lens, 11 elements, 16.75 to 26.72 mm, f/2.2 to 2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d10, d12, d14, d22, d24
    1: (16.75, 2.2, 20.4, 22.19, 1.1, 33.5, 0.517416),
    2: (21.16, 2.49, 9.91, 23.04, 1.82, 39.3, 0.422819),
    3: (26.72, 2.82, 2.01, 22.57, 2.93, 45.91, 0.26722),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    15: (-1.0, -1.2230718e-04, -4.2430283e-05, -3.4092379e-06, -8.6972222e-08, 7.1484629e-09, 1.1757361e-09, 1.1978347e-10, 1.0324842e-11, 5.597268e-13, -3.3085418e-14, -1.0588648e-14, -3.6622081e-16, -1.2626284e-15, 4.4199041e-17, 8.6690083e-18, 2.0826063e-21, 2.4986267e-37, 3.9921875e-38),
    16: (-1.0, -8.9500376e-05, 6.7172376e-06, -2.5483986e-06, 8.7431785e-09, 1.1929007e-08, 9.5934489e-10, -1.896446e-11, -1.4717821e-11, -2.0964357e-12, -9.0025225e-14, 3.7881613e-14, 1.169165e-14, -1.8769971e-15, 7.2676141e-17, -1.1646457e-18, -8.7157272e-33, -7.3608398e-38, -1.0839844e-38),
}  # fmt: skip


def rows(d10, d12, d14, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (58.242, 5.6, (1.5168, 64.2)),  # 1: stop
        (261.274, 0.5, None),
        (37.478, 1.61, (1.755, 52.3)),
        (20.346, 5.25, None),
        (83.631, 1.4, (1.834, 37.2)),  # 5
        (23.466, 3.89, None),
        (217.203, 3.74, (1.84666, 23.8)),
        (-53.12, 0.22, None),
        (-52.76, 1.3, (1.6779, 55.3)),
        (43.29, d10, None),  # 10
        (44.643, 3.92, (1.54814, 45.8)),
        (-117.149, d12, None),
        (24.256, 4.16, (1.72, 46)),
        (-56.377, d14, None),
        (433.084, 1.5, (1.68893, 31.1)),  # 15
        (18.185, 3.04, None),
        (-23.848, 1.2, (1.80518, 25.4)),
        (204.612, 0.15, None),
        (376.565, 3.21, (1.58313, 59.4)),
        (-29.925, 0.53, None),  # 20
        (244.913, 4.98, (1.6393, 44.9)),
        (-20.232, d22, None),
        (0.0, 3.0, (1.48749, 70.2)),
        (0.0, d24, None),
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
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
