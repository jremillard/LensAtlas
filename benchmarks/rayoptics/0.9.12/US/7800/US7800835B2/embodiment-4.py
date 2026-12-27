"""US7800835B2/embodiment-4: zoom lens, 8 elements, 18.5 to 53.5 mm, f/3.6 to 5.76. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d16
    1: (18.5, 3.6, 41.6817, 37.04304),
    2: (31.52, 4.6, 16.9231, 50.802138),
    3: (53.5, 5.76, 2.47, 74.029818),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.89e-05, 1.7906e-08, -9.8843e-11, 1.5008e-13),
    4: (-1.0139, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 5.8947e-05, -4.7675e-09, 2.3015e-09, -1.2841e-11),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (69.9988, 1.7, (1.7725, 49.6)),  # 1
        (17.9114, 2.7388, None),
        (18.4919, 2.0, (1.529962, 55.8)),
        (12.2427, 9.5136, None),
        (25.785, 3.1109, (1.846663, 23.7)),  # 5
        (38.3592, d6, None),
        (19.6539, 3.7853, (1.603111, 60.6)),
        (-508.0815, 3.0222, None),
        (0.0, 2.0, None),  # 9: stop
        (22.2449, 3.607, (1.487489, 70.4)),  # 10
        (-21.6354, 1.0, (1.834001, 37.3)),
        (25.9142, 1.7543, None),
        (733.9116, 1.0, (1.529962, 55.8)),
        (-81.3911, 2.6716, None),
        (-25.727, 2.0, (1.516798, 64.1)),  # 15
        (-15.0183, d16, None),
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
