"""US9104017B2/embodiment-2: zoom lens, 26 elements, 8 to 164.11 mm, f/1.97 to 2.75. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31  # not given in the patent

POSITIONS = {  # focal length, F-number, d18, d27, d30, d51
    1: (8.0, 1.97, 2.28, 53.2, 4.85, 8.538682),
    2: (48.49, 1.95, 43.15, 6.37, 10.81, 8.554838),
    3: (164.11, 2.75, 53.44, 5.59, 1.3, 8.542315),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    19: (-1423.17, 1.7145e-05, 3.71629e-05, -2.01987e-06, 1.91864e-09, 2.03343e-09, -3.96049e-10, -3.39056e-12, 3.8444e-12, -6.48408e-14, -5.88236e-15),
    24: (1.1598, -4.34636e-05, -6.20631e-06, -1.05401e-06, 5.61707e-08, 2.67413e-09, -1.23147e-09, 1.75172e-10, 3.0074e-12, -1.68464e-12, 6.7212e-14),
}  # fmt: skip


def rows(d18, d27, d30, d51):
    """Surfaces 1 to 51: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (635.963, 3.12, (1.64, 60.1)),  # 1
        (132.576, 13.35, None),
        (-304.897, 2.9, (1.497, 81.5)),
        (168.803, 1.92, None),
        (184.712, 9.75, (1.43387, 95.1)),  # 5
        (-384.21, 0.15, None),
        (252.194, 2.6, (1.84666, 23.8)),
        (103.58, 1.26, None),
        (118.656, 12.5, (1.43387, 95.1)),
        (-231.352, 17.86, None),  # 10
        (113.023, 12.49, (1.59522, 67.7)),
        (-163.251, 0.45, None),
        (-161.806, 2.37, (1.7725, 49.6)),
        (-399.495, 0.15, None),
        (103.772, 9.1, (1.497, 81.5)),  # 15
        (-1123.478, 0.15, None),
        (61.402, 6.68, (1.59522, 67.7)),
        (104.593, d18, None),
        (211.537, 1.0, (1.883, 40.8)),
        (13.555, 6.4, None),  # 20
        (-48.675, 5.92, (1.92286, 18.9)),
        (-16.822, 0.75, (1.883, 40.8)),
        (248.618, 0.19, None),
        (26.79, 5.69, (1.56732, 42.8)),
        (-40.427, 0.83, None),  # 25
        (-35.916, 0.75, (1.883, 40.8)),
        (1266.739, d27, None),
        (-27.875, 0.75, (1.816, 46.6)),
        (64.23, 3.8, (1.8081, 22.8)),
        (-137.856, d30, None),  # 30
        (0.0, 1.3, None),  # 31: stop
        (-126.052, 4.06, (1.67003, 47.2)),
        (-31.943, 0.14, None),
        (43.506, 5.62, (1.51823, 58.9)),
        (-122.349, 0.2, None),  # 35
        (82.04, 6.03, (1.48749, 70.2)),
        (-40.84, 1.15, (1.883, 40.8)),
        (177.69, 35.3, None),
        (37.769, 6.86, (1.51823, 58.9)),
        (-50.856, 1.0, None),  # 40
        (-221.775, 1.0, (1.883, 40.8)),
        (28.189, 4.4, (1.48749, 70.2)),
        (183.482, 0.5, None),
        (78.324, 6.82, (1.48749, 70.2)),
        (-21.482, 1.0, (1.883, 40.8)),  # 45
        (-56.126, 1.18, None),
        (41.302, 4.22, (1.48749, 70.2)),
        (-337.86, 4.5, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),  # 50
        (0.0, d51, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
