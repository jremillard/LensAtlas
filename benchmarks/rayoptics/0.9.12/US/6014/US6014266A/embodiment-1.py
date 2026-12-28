"""US6014266A/embodiment-1: zoom lens, 6 elements, 23.1 to 66.078 mm, f/5.64 to 8.56. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d9, d13
    1: (23.1, 5.64, 1.2, 8.958, 6.241),
    2: (28.177, 6.59, 3.477, 7.221, 10.118),
    3: (33.888, 6.29, 6.395, 5.825, 13.929),
    4: (42.33, 6.39, 8.027, 4.327, 20.29),
    5: (53.09, 7.73, 9.62, 3.041, 28.198),
    6: (66.078, 8.56, 10.8, 2.001, 37.794),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    9: (-0.5, 0.00014607, 1.7661e-06, -1.5706e-07, 4.433e-09),
    10: (0.5, 0.0001438, 7.4e-07, -1.7e-08, 2.56e-10),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-14.6478, 0.9, (1.7495, 35.19)),  # 1
        (-26.5152, 0.4, None),
        (36.1394, 2.1, (1.48749, 70.45)),
        (-18.9401, d4, None),
        (0.0, 2.0, None),  # 5: stop
        (-5.8986, 0.9, (1.744, 45)),
        (-9.5712, 0.1, None),
        (79.3344, 3.1, (1.5145, 63.05)),
        (-6.8265, d9, None),
        (-28.65, 2.0, (1.66547, 55.18)),  # 10
        (-21.3549, 2.4, None),
        (-8.987, 0.9, (1.6935, 53.75)),
        (-583.715, d13, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
