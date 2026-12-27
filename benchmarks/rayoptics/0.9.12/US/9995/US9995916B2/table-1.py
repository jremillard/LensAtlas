"""US9995916B2/table-1: zoom lens, 14 elements, 4.42 to 170 mm, f/1.6 to 5.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, d7, d14, d17, d19, d22, d24
    1: (4.42, 1.6, 0.7, 30.147, 1.037, 15.142, 5.004, 1.7),
    2: (42.0, 3.8, 22.697, 8.15, 3.188, 3.966, 10.928, 4.802),
    3: (170.0, 5.2, 28.724, 2.123, 6.817, 7.525, 1.0796, 7.4626),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.7579, 5.2094e-05, -4.4645e-06, -3.0115e-07, 8.4856e-09),
    14: (0.0, 1.6334e-04, -5.4602e-06, -1.8911e-07, 6.8625e-09),
    16: (-0.428, -6.2456e-05, -3.2351e-07, 1.2577e-09, -5.0848e-12),
    17: (2.69, 3.8008e-05, -1.6452e-07, 2.1302e-09, -7.8815e-12),
    20: (-0.4829, -1.0807e-04, -2.6084e-07, -3.0116e-09, 2.0419e-10),
    23: (0.0, 2.7687e-04, -3.2595e-05, 9.1734e-07, -3.1141e-08),
    24: (2.2788, 2.1811e-05, -8.2425e-05, 2.7803e-06, -1.8289e-07),
    25: (3.9773, 1.1061e-03, -5.3792e-05, 3.1234e-06, -1.2247e-07),
    26: (-12.8, 4.8356e-04, -8.7436e-06, 8.8795e-07, -7.8299e-08),
}  # fmt: skip


def rows(d7, d14, d17, d19, d22, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (124.284, 1.0, (2.001, 29.13)),  # 1
        (39.583, 5.9, (1.497, 81.61)),
        (-172.116, 0.15, None),
        (39.963, 4.4, (1.497, 81.61)),
        (565.612, 0.15, None),  # 5
        (37.13, 3.5, (1.8042, 46.5)),
        (114.582, d7, None),
        (69.372, 0.6, (2.001, 29.13)),
        (8.314, 2.999, None),
        (-20.021, 0.5, (1.881, 40.14)),  # 10
        (21.984, 2.7, (1.95906, 17.47)),
        (-13.862, 0.333, None),
        (-10.704, 0.5, (1.85135, 40.1)),
        (300.0, d14, None),
        (0.0, 0.5, None),  # 15: stop
        (11.673, 4.6, (1.61881, 63.85)),
        (-30.0, d17, None),
        (23.221, 0.7, (1.95375, 32.32)),
        (10.652, d19, None),
        (11.312, 4.539, (1.4971, 81.56)),  # 20
        (-9.609, 0.7, (2.00069, 25.46)),
        (-12.959, d22, None),
        (103.802, 0.5, (1.8208, 42.71)),
        (8.166, d24, None),
        (22.462, 1.799, (1.53116, 56.04)),  # 25
        (-11.883, 1.6, None),
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 3.3, None),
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
