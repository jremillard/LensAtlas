"""US7554748B2/embodiment-2: zoom lens, 4 elements, 4.5 to 9 mm, f/2.8 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d9
    1: (4.5, 2.8, 4.81, 4.49),
    2: (6.75, 4.0, 1.6, 5.77),
    3: (9.0, 5.0, 0.0, 7.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.89009e-03, -1.01406e-03, 2.16546e-04, -3.89653e-05),
    4: (0.0, -9.23171e-03, 6.94278e-05, -1.1014065e-04, -3.40475e-06),
    8: (0.0, 9.7394e-02, -1.2124e-02, 1.0219e-03, 3.6711962e-04),
    9: (0.0, 8.8499e-02, -2.64938e-03, 1.93095e-03, 5.5377737e-04),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 11: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (7.995, 0.4, (1.69673, 56.42)),  # 1
        (2.885, 1.08, None),
        (5.901, 0.67, (1.58547, 29.91)),
        (8.661, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (2.305, 1.2, (1.6405, 60.1)),
        (-7.691, 0.29, None),
        (-1.847, 0.67, (1.58547, 29.91)),
        (-4.782, d9, None),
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
