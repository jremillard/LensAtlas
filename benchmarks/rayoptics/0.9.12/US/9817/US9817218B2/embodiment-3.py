"""US9817218B2/embodiment-3: zoom lens, 13 elements, 16.48 to 33.95 mm, f/4.04 to 4.08. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d9, d15, d17, d24
    1: (16.48, 4.04, 36.036, 4.637, 2.3, 24.419),
    2: (24.0, 4.06, 16.558, 4.595, 2.342, 32.336),
    3: (33.95, 4.08, 3.582, 4.138, 2.799, 42.209),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, 1.77e-05, -2.6479e-08, 2.4386e-11, -1.2881e-14, 2.74e-18),
    2: (-0.8324, 1.155e-05, 3.4842e-08, -5.4217e-11, 1.3366e-14, 0.0),
    5: (-0.7102, 1.9321e-05, -8.5467e-09, -5.8959e-11, 3.3438e-13, -4.7284e-16),
    13: (0.0, -1.2112e-05, -2.6747e-08, 1.1812e-10, -6.3396e-13, 0.0),
    16: (0.0, -1.154e-05, -3.0701e-08, 4.8632e-10, -6.7914e-12, 0.0),
    17: (0.0, -2.0639e-05, -2.5121e-08, 5.6597e-10, -7.3317e-12, 0.0),
    23: (0.0, -9.4433e-06, -1.3457e-07, 7.6058e-10, -7.6156e-12, 0.0),
    24: (0.0, 3.0937e-05, -3.9525e-08, 2.2625e-10, -1.7479e-12, 0.0),
}  # fmt: skip


def rows(d9, d15, d17, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1500.0, 2.8, (1.77173, 49.2)),  # 1
        (22.671, 7.22, None),
        (53.435, 1.8, (1.83945, 42.7)),
        (25.233, 0.15, (1.53699, 41.7)),
        (27.896, 9.786, None),  # 5
        (-56.848, 1.7, (1.80831, 46.5)),
        (-196.301, 0.5, None),
        (69.86, 3.963, (2.00912, 29.1)),
        (-173.89, d9, None),
        (-86.43, 1.401, (1.57124, 56)),  # 10
        (-53.74, 0.934, None),
        (0.0, 1.3, None),  # 12: stop
        (26.196, 2.8, (1.74688, 49.3)),
        (16.26, 6.0, (1.49845, 81.5)),
        (-58.708, d15, None),  # 15
        (77.4, 2.893, (1.48914, 70.3)),
        (-47.907, d17, None),
        (113.986, 0.9, (1.80831, 46.5)),
        (14.047, 3.123, (1.49845, 81.6)),
        (25.322, 1.844, None),  # 20
        (22.965, 6.806, (1.49845, 81.6)),
        (-18.998, 3.165, None),
        (-36.848, 1.435, (1.77767, 47.1)),
        (55.0, d24, None),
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
