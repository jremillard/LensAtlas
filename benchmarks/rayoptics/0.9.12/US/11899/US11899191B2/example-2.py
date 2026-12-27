"""US11899191B2/example-2: zoom lens, 24 elements, 21 to 80.57 mm, f/1.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22

POSITIONS = {  # focal length, F-number, d14, d21, d22, d27
    1: (21.0, 1.51, 0.95, 12.57, 25.12, 31.13),
    2: (65.01, 1.51, 49.84, 2.33, 14.22, 3.38),
    3: (80.57, 1.51, 54.23, 3.46, 5.69, 6.38),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -8.18901e-08, -1.90678e-11, 1.42909e-15),
    15: (0.0, 2.01415e-06, -1.2188e-09, 1.66437e-12),
    23: (0.0, -1.06285e-06, 8.18942e-10, -8.94142e-13),
}  # fmt: skip


def rows(d14, d21, d22, d27):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (616.916, 5.26, (1.6727, 32.1)),  # 1
        (-611.974, 0.2, None),
        (902.99, 3.0, (1.883, 40.8)),
        (77.552, 28.5, None),
        (-114.06, 2.4, (1.883, 40.8)),  # 5
        (-2333.301, 3.85, (1.85478, 24.8)),
        (-1217.691, 1.99, None),
        (496.893, 10.82, (1.6779, 55.3)),
        (-121.983, 0.3, None),
        (159.534, 2.5, (1.84666, 23.8)),  # 10
        (83.439, 14.72, (1.59522, 67.7)),
        (-347.942, 0.2, None),
        (79.631, 12.48, (1.76385, 48.5)),
        (-5902.728, d14, None),
        (152.792, 1.5, (1.76385, 48.5)),  # 15
        (28.62, 9.43, None),
        (-129.69, 1.5, (1.59522, 67.7)),
        (37.771, 8.2, (1.84666, 23.8)),
        (-1590.048, 5.58, None),
        (-30.852, 1.5, (1.8919, 37.1)),  # 20
        (-60.293, d21, None),
        (0.0, d22, None),  # 22: stop
        (-500.0, 3.27, (1.76385, 48.5)),
        (-251.685, 0.2, None),
        (113.225, 7.31, (1.816, 46.6)),  # 25
        (-175.174, 1.5, (1.84666, 23.8)),
        (-276.027, d27, None),
        (133.274, 1.5, (1.95906, 17.5)),
        (41.926, 10.03, (1.43875, 94.9)),
        (-202.725, 0.19, None),  # 30
        (2390.124, 1.81, (2.001, 29.1)),
        (-593.662, 0.2, None),
        (50.542, 10.22, (1.89286, 20.4)),
        (-112.105, 1.3, (1.755, 52.3)),
        (-1072.603, 7.6, None),  # 35
        (261.912, 1.3, (1.84666, 23.8)),
        (24.084, 5.05, (1.755, 52.3)),
        (35.09, 2.92, None),
        (69.779, 9.63, (1.883, 40.8)),
        (-35.412, 1.3, (1.84666, 23.8)),  # 40
        (-246.393, 39.0, None),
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
