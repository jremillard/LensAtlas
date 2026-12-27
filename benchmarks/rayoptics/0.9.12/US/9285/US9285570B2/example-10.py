"""US9285570B2/example-10: zoom lens, 13 elements, 4.33 to 20.79 mm, f/1.41 to 2.3. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d3, d11, d22, d24
    1: (4.33, 1.41, 0.3, 18.5, 1.29, 6.12),
    2: (9.48, 1.81, 6.8, 6.4, 3.14, 8.77),
    3: (20.79, 2.3, 15.73, 1.95, 10.89, 8.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -5.23081e-05, -9.36403e-07, -2.59551e-08, -1.67452e-09),
    7: (0.0, -1.61371e-04, 2.00053e-06, -1.86006e-07, -1.78281e-09),
    13: (0.0, -1.06873e-04, 8.6667e-07, -3.76373e-08, 1.09596e-09),
    14: (0.0, 1.84878e-04, -6.30759e-07, 3.67989e-08, 0.0),
    22: (0.0, -3.16628e-05, 3.28018e-07, -2.59225e-08, 0.0),
    23: (0.0, -3.63964e-05, 1.42219e-07, 2.20879e-09, 0.0),
}  # fmt: skip


def rows(d3, d11, d22, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.351, 0.6, (1.94595, 17.98)),  # 1
        (20.0, 4.05, (1.7725, 49.6)),
        (126.326, d3, None),
        (48.078, 0.4, (1.883, 40.76)),
        (6.638, 4.92, None),  # 5
        (-17.274, 0.4, (1.7432, 49.34)),
        (60.049, 0.39, None),
        (-120.845, 1.33, (1.94595, 17.98)),
        (-32.157, 0.1, None),
        (23.594, 1.06, (1.94595, 17.98)),  # 10
        (42.083, d11, None),
        (0.0, 0.1, None),  # 12: stop
        (9.377, 2.52, (1.85135, 40.1)),
        (-75.696, 0.6, None),
        (10.511, 0.55, (2.00069, 25.46)),  # 15
        (7.38, 0.4, (1.92286, 18.9)),
        (6.633, 1.97, None),
        (-28.937, 0.4, (1.8081, 22.76)),
        (12.534, 2.79, (1.58913, 61.14)),
        (-12.932, 0.2, None),  # 20
        (-15.332, 1.02, (1.8061, 40.92)),
        (-11.942, d22, None),
        (11.827, 2.42, (1.497, 81.54)),
        (70.0, d24, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 25
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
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
