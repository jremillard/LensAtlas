"""US6940655B2/example-1: zoom lens, 12 elements, 12.3 to 23.3 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d8, d20
    1: (12.3, 4.1, 25.95663, 37.99664),
    2: (18, 4.1, 9.88203, 48.43207),
    3: (23.3, 4.1, 1.99178, 58.13521),
}

ASPHERES = {  # surface: conic constant, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (-14.9624, 0.0, 7.0386e-07, 0.0, 1.2342e-10, 0.0, 2.3507e-13, 0.0, 4.7875e-16, 0.0, 1.3662e-19, 0.0, 0.0),
    2: (-1.6055, 2.6968e-05, -4.777e-06, 0.0, -3.1245e-09, 0.0, 1.2368e-12, 0.0, 3.3971e-15, 0.0, 1.6057e-17, 0.0, 4.1171e-21),
    6: (-0.6586, 2.5582e-05, 3.6794e-05, 0.0, -6.9701e-08, 0.0, 7.1618e-10, 0.0, -3.182e-12, 0.0, 1.9011e-17, 0.0, 3.2012e-18),
    19: (0.4732, 3.7935e-06, -3.8764e-06, 0.0, -6.0202e-08, 0.0, -9.0241e-10, 0.0, -1.9062e-12, 0.0, 0.0, 0.0, 0.0),
    20: (-0.3597, -8.1158e-07, -1.9195e-06, 0.0, -7.6231e-08, 0.0, -3.7054e-10, 0.0, -4.0392e-12, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (78.0922, 2.0, (1.744429, 49.55)),  # 1
        (19.6266, 16.65, None),
        (242.6225, 5.0, (1.58144, 40.75)),
        (-65.8923, 1.5, (1.7725, 49.61)),
        (16.1, 0.1, (1.55389, 38.09)),  # 5
        (16.226, 4.8, None),
        (23.3293, 4.0, (1.7552, 27.51)),
        (93.0176, d8, None),
        (30.6806, 0.9, (1.741, 52.67)),
        (16.8907, 3.0, (1.54814, 45.79)),  # 10
        (-82.9562, 3.43377, None),
        (0.0, 1.0, None),  # 12: stop
        (-4845.7452, 9.0, (1.49782, 82.52)),
        (-11.9598, 1.35, (1.804, 46.58)),
        (-24.9515, 6.95, None),  # 15
        (774.8986, 0.9, (1.8044, 39.59)),
        (20.0882, 6.5, (1.49782, 82.52)),
        (-15.3138, 1.0, None),
        (-19.8294, 2.0, (1.60602, 57.44)),
        (-23.8261, d20, None),  # 20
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
