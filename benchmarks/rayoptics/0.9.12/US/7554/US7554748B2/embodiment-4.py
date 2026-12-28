"""US7554748B2/embodiment-4: zoom lens, 4 elements, 4.5 to 9 mm, f/2.8 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d9
    1: (4.5, 2.8, 4.76, 4.44),
    2: (6.75, 3.8, 1.59, 5.73),
    3: (9.0, 4.6, 0.0, 7.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.52464e-03, -5.26442e-04, 1.60681e-04, -3.40622e-05),
    4: (0.0, -6.88161e-03, 4.7295e-04, -1.416056e-04, -2.16651e-06),
    6: (0.0, -5.66322e-03, 5.91466e-03, -2.71534e-03, 5.88739e-04),
    7: (0.0, -8.1015e-03, 2.04669e-02, -3.48009e-03, -1.45236e-03),
    8: (0.0, 4.85359e-02, 1.68766e-02, -9.59511e-03, -3.2613383e-04),
    9: (0.0, 6.25605e-02, 1.85125e-02, -1.0458e-02, 3.46141e-03),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 11: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (10.792, 0.4, (1.75398, 52.43)),  # 1
        (3.074, 1.17, None),
        (8.985, 0.68, (1.7552, 27.56)),
        (20.829, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (2.187, 1.27, (1.69673, 56.42)),
        (-18.339, 0.21, None),
        (-3.085, 0.68, (1.80518, 25.36)),
        (-15.12, d9, None),
        (0.0, 0.4, (1.52308, 58.57)),  # 10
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
print(json.dumps(out))
