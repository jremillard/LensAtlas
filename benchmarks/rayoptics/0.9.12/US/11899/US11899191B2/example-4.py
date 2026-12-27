"""US11899191B2/example-4: zoom lens, 26 elements, 40 to 99.97 mm, f/1.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 30

POSITIONS = {  # focal length, F-number, d14, d21, d24, d29
    1: (40.0, 1.51, 1.3, 19.22, 13.4, 19.62),
    2: (85.0, 1.51, 35.97, 2.8, 6.75, 8.02),
    3: (99.97, 1.51, 41.3, 2.8, 2.5, 6.95),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 2.42678e-09, 6.30738e-12, -1.54807e-15),
    25: (0.0, -1.02688e-06, 4.84075e-11, -8.15923e-14),
}  # fmt: skip


def rows(d14, d21, d24, d29):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1125.145, 3.0, (1.883, 40.8)),  # 1
        (298.167, 7.39, None),
        (-277.896, 4.87, (1.68893, 31.1)),
        (-161.588, 29.56, None),
        (-157.178, 2.4, (1.883, 40.8)),  # 5
        (206.924, 3.84, (1.85478, 24.8)),
        (887.076, 2.0, None),
        (382.89, 7.21, (1.6779, 55.3)),
        (-166.825, 0.3, None),
        (255.276, 2.5, (1.85478, 24.8)),  # 10
        (83.685, 11.88, (1.59522, 67.7)),
        (-360.19, 0.2, None),
        (81.474, 8.42, (1.76385, 48.5)),
        (427.449, d14, None),
        (1195.64, 1.5, (1.76385, 48.5)),  # 15
        (48.644, 6.81, None),
        (-122.706, 1.5, (1.53775, 74.7)),
        (54.16, 5.64, (1.84666, 23.8)),
        (630.72, 4.07, None),
        (-70.435, 1.5, (1.883, 40.8)),  # 20
        (-159.956, d21, None),
        (-87.166, 3.88, (1.89286, 20.4)),
        (-48.815, 1.5, (1.74951, 35.3)),
        (800.734, d24, None),
        (165.464, 6.49, (1.76385, 48.5)),  # 25
        (-110.252, 0.2, None),
        (46.711, 14.83, (1.816, 46.6)),
        (-133.356, 1.5, (1.77047, 29.7)),
        (42.874, d29, None),
        (0.0, 1.0, None),  # 30: stop
        (171.168, 1.5, (1.85896, 22.7)),
        (38.347, 9.1, (1.43875, 94.9)),
        (2254.89, 0.2, None),
        (97.675, 6.51, (1.90525, 35)),
        (-648.462, 4.65, None),  # 35
        (52.968, 10.86, (1.89286, 20.4)),
        (-66.383, 1.3, (1.79952, 42.2)),
        (-316.352, 0.31, None),
        (559.86, 1.3, (1.85478, 24.8)),
        (23.0, 6.92, (1.816, 46.6)),  # 40
        (35.0, 4.79, None),
        (93.866, 6.65, (1.816, 46.6)),
        (-36.403, 1.3, (1.85478, 24.8)),
        (-246.393, 39.62, None),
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
