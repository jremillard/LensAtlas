"""US9866758B2/example-6: zoom lens, 14 elements, 3.49 to 290 mm, f/3.5 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d14, d23, d26
    1: (3.49, 3.5, 0.75, 28.81, 19.72, 5.29, 7.97),
    2: (11.78, 4.5, 7.42, 6.13, 10.03, 19.0, 13.92),
    3: (290.0, 8.0, 78.69, 0.4, 0.09, 42.53, 2.84),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 1.38992e-04, -2.45174e-06, 6.04259e-08),
    9: (0.0, 9.55537e-05, -2.48598e-07, 5.31277e-09),
    15: (-0.906973, -1.27074e-05, 1.89998e-06, -5.60601e-09),
    16: (0.0, 2.77052e-05, 2.31537e-06, -1.67388e-08),
}  # fmt: skip


def rows(d5, d13, d14, d23, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (102.159, 1.45, (1.83481, 42.7)),  # 1
        (53.829, 6.8, (1.43875, 94.9)),
        (-185.113, 0.05, None),
        (46.447, 4.65, (1.43875, 94.9)),
        (182.26, d5, None),  # 5
        (-539.006, 0.75, (1.883, 40.8)),
        (8.496, 3.21, None),
        (41.656, 0.6, (1.85135, 40.1)),
        (18.769, 2.33, None),
        (-46.872, 0.6, (2.001, 29.1)),  # 10
        (46.872, 0.1, None),
        (21.507, 2.5, (1.95906, 17.5)),
        (-83.989, d13, None),
        (0.0, d14, None),  # 14: stop
        (10.068, 3.6, (1.55332, 71.7)),  # 15
        (-47.055, 1.09, None),
        (24.823, 0.6, (1.804, 46.6)),
        (11.007, 0.25, None),
        (12.827, 0.6, (2.001, 29.1)),
        (8.694, 3.25, (1.497, 81.5)),  # 20
        (-33.176, 0.66, None),
        (35.805, 0.7, (1.48749, 70.2)),
        (13.171, d23, None),
        (25.959, 2.25, (1.883, 40.8)),
        (-30.69, 0.5, (2.00069, 25.5)),  # 25
        (249.251, d26, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 1.0, None),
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
print(json.dumps(out))
