"""US7554748B2/embodiment-9: zoom lens, 4 elements, 4.5 to 9 mm, f/3.1 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d9
    1: (4.5, 3.1, 5.38, 4.72),
    2: (6.75, 3.8, 2.06, 6.06),
    3: (9.0, 4.6, 0.4, 7.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 8.15509e-04, -5.85306e-05, -3.84747e-06, 3.76894e-07),
    2: (0.0, -6.72645e-04, 2.39301e-04, -5.40018e-05, 2.54959e-06),
    3: (0.0, -5.33959e-03, -8.49194e-04, 2.956397e-04, -4.52691e-05),
    4: (0.0, -9.03369e-03, 3.47341e-04, -9.08912e-05, -8.6698e-06),
    6: (0.0, -2.72684e-03, 1.34701e-03, -7.22203e-04, 1.45704e-04),
    7: (0.0, 1.8702e-03, 7.75791e-03, -3.17591e-03, 3.39316e-05),
    8: (0.0, 9.20738e-02, -1.78235e-02, 2.09071e-03, -6.75376e-04),
    9: (0.0, 9.40175e-02, -1.38981e-02, 4.30161e-03, -1.43722e-04),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 11: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (8.262, 0.4, (1.75397, 52.43)),  # 1
        (2.852, 0.96, None),
        (4.796, 0.78, (1.58547, 29.91)),
        (7.754, d4, None),
        (0.0, 0.4, None),  # 5: stop
        (2.378, 1.49, (1.64049, 60.1)),
        (-6.079, 0.17, None),
        (-2.242, 0.6, (1.58547, 29.91)),
        (-14.286, d9, None),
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
