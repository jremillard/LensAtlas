"""US10634878B2/data-5: zoom lens, 11 elements, 15.4 to 58 mm, f/2.06 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d10, d16, d20, d22
    1: (15.4, 2.06, 0.93, 19.9, 2.13, 3.09, 7.15, 8.55),
    2: (29.9, 3.5, 10.03, 10.0, 0.36, 4.75, 18.07, 6.41),
    3: (58.0, 5.0, 19.66, 1.76, 0.6, 6.33, 32.44, 3.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -2.70312e-05, 1.81565e-07, 3.61239e-11),
    7: (0.0, -2.62482e-05, 2.54496e-07, -1.73565e-11),
    11: (0.0, -3.12027e-05, 4.12187e-08, 5.8029e-10),
    12: (0.0, 1.75769e-05, 1.77088e-07, 0.0),
    20: (0.0, 2.36822e-05, -2.76179e-08, 6.96926e-10),
    22: (0.0, 7.98026e-05, -2.19269e-07, 1.127e-09),
}  # fmt: skip


def rows(d3, d9, d10, d16, d20, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (53.363, 1.2, (1.92286, 18.9)),  # 1
        (39.151, 4.0, (1.804, 46.6)),
        (565.753, d3, None),
        (-1047.94, 0.85, (1.883, 40.8)),
        (15.92, 5.58, None),  # 5
        (-116.623, 1.0, (1.59349, 67)),
        (28.424, 0.3, None),
        (22.099, 2.77, (1.89286, 20.4)),
        (63.415, d9, None),
        (0.0, d10, None),  # 10: stop
        (15.387, 4.72, (1.804, 46.6)),
        (-99.467, 0.2, None),
        (21.029, 3.0, (1.883, 40.8)),
        (-59.848, 0.6, (2.00069, 25.5)),
        (11.045, 3.0, None),  # 15
        (0.0, d16, None),
        (41.297, 2.2, (1.804, 46.6)),
        (-26.211, 2.77, None),
        (-73.189, 0.7, (1.57501, 41.5)),
        (24.205, d20, None),  # 20
        (-31.505, 3.2, (1.5316, 55.8)),
        (-15.599, d22, None),
        (0.0, 1.33, (1.51633, 64.1)),
        (0.0, 0.5, None),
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
print(json.dumps(out))
