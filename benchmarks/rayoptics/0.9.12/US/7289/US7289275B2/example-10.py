"""US7289275B2/example-10: zoom lens, 7 elements, 4.69 to 21.6 mm, f/2.56 to 5.97. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d12, d14
    1: (4.69, 2.56, 20.33, 4.02, 4.33),
    2: (21.6, 5.97, 1.8, 26.52, 3.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.57269, 9.31352e-04, -9.32116e-07, 1.10249e-08, 3.97985e-10),
    8: (-0.17787, 5.38565e-05, 2.46566e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.278, 1.8, (1.882997, 40.8)),  # 1
        (5.123, 2.84, None),
        (9.485, 1.75, (1.92286, 18.9)),
        (16.168, d4, None),
        (0.0, 0.4, None),  # 5: stop
        (13.007, 1.5, (1.693501, 53.2)),
        (690.521, 0.1, None),
        (6.185, 2.25, (1.696797, 55.5)),
        (-18.336, 1.6, (1.901355, 31.6)),
        (5.092, 0.81, None),  # 10
        (23.853, 1.3, (1.719995, 50.2)),
        (-17.457, d12, None),
        (18.33, 1.6, (1.48749, 70.2)),
        (-36.938, d14, None),
        (0.0, 1.0, (1.51633, 64.1)),  # 15
        (0.0, 0.500551, None),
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
print(json.dumps(out))
