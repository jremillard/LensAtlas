"""US6195210B1/embodiment-1: zoom lens, 5 elements, 39.188 to 73.621 mm, f/4.66 to 8.75. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6

POSITIONS = {  # focal length, F-number, d6, d10
    1: (39.188, 4.66, 10.49, 10.2037),
    2: (56.886, 6.76, 4.68, 27.8457),
    3: (73.621, 8.75, 1.75, 44.5585),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    2: (14.976, 6.36154e-05, -3.23522e-07, 3.00462e-08, -3.06289e-10),
    7: (42.031, 9.08647e-05, 1.20246e-07, 1.76842e-08, -1.21194e-10),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (30.899, 1.59, (1.49241, 57.66)),  # 1
        (32.414, 1.33, None),
        (298.073, 1.09, (1.58144, 40.75)),
        (9.773, 12.16, (1.51823, 58.9)),
        (-12.945, 0.62, None),  # 5
        (0.0, d6, None),  # 6: stop
        (-56.016, 2.46, (1.52542, 55.78)),
        (-48.938, 6.96, None),
        (-9.995, 1.92, (1.52542, 55.78)),
        (-39.286, d10, None),  # 10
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
