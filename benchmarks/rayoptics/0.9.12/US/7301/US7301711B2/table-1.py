"""US7301711B2/table-1: zoom lens, 20 elements, 16.48 to 43.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d5, d17, d26, d35; F/4 is assumed, no result depends on it
    1: (16.48, 4.0, 2.6, 20.4, 5.27, 39.125714),
    2: (28.0, 4.0, 17.28, 9.63, 3.27, 50.626546),
    3: (43.7, 4.0, 31.46, 4.1, 2.0, 62.009015),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 9.8737e-06, -9.0407e-09, 1.5467e-11),
    20: (0.0, 1.9799e-06, 1.8122e-08, 0.0),
    34: (0.0, -1.5624e-05, -1.3496e-08, -2.58e-11),
}  # fmt: skip


def rows(d5, d17, d26, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (169.039, 2.4, (1.84666, 23.8)),  # 1: stop
        (83.127, 6.18, (1.713, 53.9)),
        (405.538, 0.2, None),
        (62.576, 4.56, (1.7725, 49.6)),
        (115.537, d5, None),  # 5
        (65.59, 0.1, (1.527, 43.7)),
        (52.077, 1.5, (1.83476, 42.7)),
        (14.39, 4.98, None),
        (72.874, 1.3, (1.82036, 38.2)),
        (34.77, 2.67, None),  # 10
        (-110.243, 1.3, (1.83351, 42.9)),
        (39.111, 0.1, None),
        (27.17, 6.02, (1.83499, 30.2)),
        (-53.596, 1.01, None),
        (-27.209, 1.2, (1.80401, 46.6)),  # 15
        (34.64, 2.82, (1.80518, 25.4)),
        (-90.965, d17, None),
        (72.668, 2.84, (1.497, 81.6)),
        (-646.101, 0.2, None),
        (32.05, 0.1, (1.52972, 42.7)),  # 20
        (31.381, 2.9, (1.48749, 70.2)),
        (98.943, 0.4, None),
        (33.974, 5.09, (1.48749, 70.2)),
        (-106.785, 2.44, None),
        (-29.027, 1.4, (1.834, 37.2)),  # 25
        (103.423, d26, None),
        (43.329, 6.56, (1.48749, 70.2)),
        (-33.479, 0.5, None),
        (71.964, 4.14, (1.497, 81.6)),
        (-58.267, 1.2, (1.80518, 25.4)),  # 30
        (-285.379, 0.61, None),
        (-691.111, 1.2, (1.80804, 33.2)),
        (463.219, 0.93, None),
        (0.0, 3.0, (1.69806, 54.1)),
        (-56.873, d35, None),  # 35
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
