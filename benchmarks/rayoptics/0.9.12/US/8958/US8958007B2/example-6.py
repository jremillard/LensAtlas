"""US8958007B2/example-6: zoom lens, 9 elements, 18.5 to 50 mm, f/3.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d6, d19
    1: (18.5, 3.6, 38.6, 35.41),
    2: (31.1, 4.46, 14.11, 47.57),
    3: (50.0, 5.8, 0.52, 65.82),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -5.13651e-06, -4.27025e-08, 1.32976e-10, -6.45914e-13),
}  # fmt: skip


def rows(d6, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (40.673, 1.5, (1.7725, 49.6)),  # 1
        (18.946, 5.07, None),
        (55.594, 1.2, (1.804, 46.6)),
        (19.022, 5.6, None),
        (23.964, 3.2, (1.78472, 25.7)),  # 5
        (47.434, d6, None),
        (40.959, 2.0, (1.51633, 64.1)),
        (-201.861, 4.45, None),
        (-28.676, 0.9, (1.7725, 49.6)),
        (-85.337, 1.54, None),  # 10
        (32.423, 3.0, (1.6779, 55.3)),
        (-46.634, 1.04, None),
        (0.0, 0.98, None),  # 13: stop
        (21.471, 2.5, (1.60311, 60.6)),
        (977.344, 0.91, None),  # 15
        (-44.615, 3.66, (1.738, 32.3)),
        (16.43, 2.56, None),
        (70.329, 2.5, (1.51742, 52.4)),
        (-24.874, d19, None),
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
