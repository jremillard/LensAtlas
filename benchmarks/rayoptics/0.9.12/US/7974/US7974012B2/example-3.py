"""US7974012B2/example-3: zoom lens, 17 elements, 18.4 to 102.5 mm, f/3.7 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d5, d14, d20, d24, d31
    1: (18.4, 3.7, 1.79, 20.718, 2.032, 9.402, 38.399728),
    2: (54.0, 5.1, 23.037, 7.77, 6.185, 5.249, 56.889225),
    3: (102.5, 5.9, 34.787, 3.0, 7.782, 3.652, 67.198089),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (23.2949, 2.55426e-06, -2.76351e-08, 2.3773e-11, -3.74852e-14),
    21: (-5.6845, -3.66407e-06, 2.99667e-08, 0.0, 0.0),
    28: (-0.0801, 1.1882e-05, 1.03377e-08, 1.69107e-11, -4.18115e-13),
}  # fmt: skip


def rows(d5, d14, d20, d24, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (168.5241, 1.8, 1.84666),  # 1: stop
        (63.9191, 7.2344, 1.60311),
        (-300.0632, 0.1, None),
        (46.7411, 4.4, 1.6968),
        (136.3067, d5, None),  # 5
        (103.2719, 0.2, 1.55389),
        (90.0, 1.25, 1.83481),
        (11.9191, 5.6078, None),
        (-56.6965, 1.0, 1.83481),
        (30.5436, 0.3053, None),  # 10
        (21.3769, 5.4731, 1.84666),
        (-30.9544, 0.3, None),
        (-25.6945, 1.0, 1.83481),
        (127.3435, d14, None),
        (0.0, 0.4, None),  # 15
        (26.9094, 1.0, 1.80518),
        (14.3402, 4.1, 1.5168),
        (-54.4001, 0.2, None),
        (28.1865, 2.777, 1.49782),
        (-48.6011, d20, None),  # 20
        (-42.8743, 1.0, 1.8061),
        (15.6173, 2.4, 1.84666),
        (61.0904, 3.0, None),
        (0.0, d24, None),
        (-18.2298, 1.0, 1.48749),  # 25
        (-33.1351, 0.1, None),
        (53.1321, 5.8599, 1.58913),
        (-19.876, 0.5, None),
        (49.8623, 7.25, 1.48749),
        (-15.8905, 1.4, 1.801),  # 30
        (-831.522, d31, None),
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
        sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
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
