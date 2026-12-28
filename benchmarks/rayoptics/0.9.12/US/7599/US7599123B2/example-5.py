"""US7599123B2/example-5: zoom lens, 12 elements, 19 to 54 mm, f/3.55 to 5.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d7, d12, d16, d20
    1: (19.0, 3.55, 28.742, 3.64, 12.587, 39.352422),
    2: (33.91, 3.55, 9.045, 9.501, 6.725, 52.098856),
    3: (54.0, 5.97, 1.722, 15.335, 0.892, 68.99028),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 1.7453e-05, 1.2299e-08, -1.6304e-11, 9.8357e-14),
    17: (36.2019, -2.9653e-05, -1.3243e-07, 1.11e-09, -1.306e-11),
}  # fmt: skip


def rows(d7, d12, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (77.0, 1.7, (1.5168, 64.12)),  # 1
        (17.2, 0.1, (1.55389, 38.09)),
        (14.913, 9.5, None),
        (-75.005, 1.0, (1.5168, 64.12)),
        (40.043, 1.0, None),  # 5
        (41.498, 2.9, (1.7847, 26.3)),
        (154.449, d7, None),
        (35.421, 2.0, (1.5168, 64.12)),
        (-112.618, 0.1, None),
        (29.412, 3.5, (1.5168, 64.12)),  # 10
        (-30.782, 1.0, (1.71736, 29.52)),
        (-346.892, d12, None),
        (0.0, 1.8, None),  # 13: stop
        (-53.525, 2.0, (1.801, 34.96)),
        (-11.753, 1.0, (1.7725, 49.61)),  # 15
        (59.45, d16, None),
        (67.189, 0.07, (1.55389, 38.09)),
        (67.0, 5.5, (1.60311, 60.68)),
        (-13.69, 1.5, (1.78472, 25.68)),
        (-23.356, d20, None),  # 20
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
