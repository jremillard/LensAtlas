"""US9715092B2/embodiment-5: zoom lens, 10 elements, 1.84 to 18.37 mm, f/1.6 to 4.9. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d8, d16, d18
    1: (1.84, 1.6, 49.61, 1.5, 2.12),
    2: (3.07, 1.84, 28.26, 2.38, 4.17),
    3: (18.37, 4.9, 1.5, 8.32, 28.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0201725, -1.22434e-05, 1.06289e-07, -8.40518e-09, 7.12164e-11),
    11: (0.0, 2.05184e-04, 9.17735e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (39.696, 1.3, (1.7725, 49.6)),  # 1
        (13.243, 4.05, None),
        (24.861, 0.9, (1.7725, 49.6)),
        (9.367, 8.71, None),
        (-24.039, 0.65, (1.6968, 55.5)),  # 5
        (30.885, 0.15, None),
        (21.828, 1.94, (1.95906, 17.5)),
        (80.313, d8, None),
        (0.0, 1.0, None),  # 9: stop
        (10.84, 5.97, (1.6935, 53.2)),  # 10
        (23.629, 2.02, None),
        (22.054, 0.4, (1.85478, 24.8)),
        (9.602, 4.23, (1.497, 81.5)),
        (-14.229, 0.15, None),
        (14.108, 1.54, (1.497, 81.5)),  # 15
        (48.947, d16, None),
        (-92.066, 0.7, (1.6968, 55.5)),
        (14.722, d18, None),
        (12.665, 2.57, (1.497, 81.5)),
        (-46.851, 2.0, None),  # 20
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, 1.5, None),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
print(json.dumps(out))
