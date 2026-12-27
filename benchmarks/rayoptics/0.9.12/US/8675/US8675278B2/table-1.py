"""US8675278B2/table-1: zoom lens, 12 elements, 4.5 to 81 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d6, d12, d20, d24, d28; F/4 is assumed, no result depends on it
    1: (4.5, 4.0, 0.4, 15.92, 5.563, 3.807, 0.588048),
    2: (19.0, 4.0, 15.124, 5.014, 8.308, 10.171, 0.584713),
    3: (81.0, 4.0, 27.439, 0.997, 18.858, 2.024, 0.594261),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -7.322e-05, -1.316e-05, 7.02e-07, -1.332e-08),
    12: (0.0, -4.612e-06, -3.441e-06, 3.197e-07, 0.0),
    14: (-1.0, -1.129e-04, 6.733e-06, 2.654e-07, -1.777e-07),
    15: (0.0, 3.024e-05, 1.825e-05, -2.052e-06, 0.0),
    21: (0.0, -1.686e-04, 3.03e-05, -2.347e-06, 5.855e-08),
    22: (0.0, 2.038e-03, -1.498e-04, 1.536e-06, 5.729e-08),
    23: (0.0, 1.995e-03, -1.602e-04, 3.426e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d20, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.605, 0.9, (2.001, 29.1)),  # 1
        (24.193, 0.2, None),
        (24.577, 3.3, (1.435, 95)),
        (1738.451, 0.1, None),
        (25.784, 2.65, (1.59282, 68.6)),  # 5
        (173.956, d6, None),
        (98.562, 0.7, (1.883, 40.8)),
        (5.65, 2.6, None),
        (-18.251, 0.7, (1.72916, 54.7)),
        (7.819, 0.1, None),  # 10
        (7.231, 1.92, (1.82115, 24.1)),
        (-1000.0, d12, None),
        (0.0, 0.6, None),  # 13: stop
        (8.257, 1.28, (1.59201, 67)),
        (-33.929, 0.1, None),  # 15
        (6.125, 1.6, (1.48749, 70.4)),
        (-12.378, 0.65, (1.90366, 31.3)),
        (-26.434, 0.1, None),
        (10.27, 0.6, (1.91082, 35.2)),
        (4.195, d20, None),  # 20
        (12.255, 2.46, (1.54358, 55.7)),
        (-13.877, 0.1, None),
        (-13.628, 0.7, (1.60641, 27.2)),
        (-145.412, d24, None),
        (0.0, 0.3, (1.5168, 64.2)),  # 25
        (0.0, 0.56, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d28, None),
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
