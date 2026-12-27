"""US9995916B2/table-13: zoom lens, 16 elements, 7.25 to 138.33 mm, f/1.98 to 5.26. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, d7, d14, d19, d24, d27, d29
    1: (7.25, 1.98, 0.395, 24.123, 9.14, 3.885, 1.322, 5.709),
    2: (25.77, 3.5, 12.051, 12.466, 1.561, 5.793, 7.484, 5.218),
    3: (138.33, 5.26, 23.568, 0.95, 0.89, 0.62, 16.644, 1.903),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 4.4557e-05, -2.9826e-07, 2.9745e-09, -5.5475e-12),
    16: (-0.43205, -2.2768e-05, 4.8967e-08, 3.8356e-09, 3.8969e-11),
    17: (0.0, 2.9307e-05, 1.2327e-07, 3.9005e-09, 2.2235e-11),
    20: (0.0, -2.341e-05, 1.9654e-07, -3.5522e-09, 6.9598e-11),
    21: (0.0, 5.9039e-05, -4.9576e-08, -7.7226e-10, 4.4344e-11),
    28: (0.0, 2.7924e-05, 2.838e-06, -3.6994e-07, 5.9604e-09),
    29: (0.0, 1.8278e-04, 6.7895e-06, -5.6931e-07, 8.6248e-09),
}  # fmt: skip


def rows(d7, d14, d19, d24, d27, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (85.355, 0.75, (1.9037, 31.31)),  # 1
        (30.738, 5.03, (1.497, 81.61)),
        (-536.47, 0.075, None),
        (34.773, 2.908, (1.497, 81.61)),
        (138.769, 0.075, None),  # 5
        (31.779, 3.004, (1.7292, 54.67)),
        (146.461, d7, None),
        (248.049, 0.1, (1.5141, 49.72)),
        (111.725, 0.7, (1.8042, 46.5)),
        (10.574, 3.224, None),  # 10
        (-17.894, 0.45, (1.8348, 42.72)),
        (12.064, 0.234, None),
        (13.088, 1.899, (1.9591, 17.47)),
        (110.144, d14, None),
        (0.0, 0.3, None),  # 15: stop
        (11.236, 2.709, (1.592, 67.02)),
        (210.176, 0.1, None),
        (16.426, 0.45, (1.9037, 31.31)),
        (11.412, d19, None),
        (12.67, 2.75, (1.729, 54.04)),  # 20
        (-143.55, 0.152, None),
        (24.921, 0.45, (1.9108, 35.25)),
        (7.899, 4.464, (1.497, 81.61)),
        (-25.595, d24, None),
        (-137.029, 0.45, (1.9108, 35.25)),  # 25
        (6.067, 2.382, (1.8081, 22.76)),
        (12.627, d27, None),
        (20.084, 1.77, (1.592, 67.02)),
        (-31.288, d29, None),
        (0.0, 0.5, (1.5163, 64.14)),  # 30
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
