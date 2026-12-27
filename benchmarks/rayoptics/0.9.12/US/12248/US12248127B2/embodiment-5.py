"""US12248127B2/embodiment-5: zoom lens, 12 elements, 20.603 to 38.803 mm, f/2.91. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d10, d16, d18, d24
    1: (20.603, 2.91, 12.353, 12.197, 2.959, 6.456, 13.001),
    2: (28.305, 2.91, 6.131, 6.641, 2.195, 7.219, 20.882),
    3: (38.803, 2.91, 1.113, 1.5, 3.438, 5.977, 27.959),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 1.50123e-05, 1.01378e-08, 1.54171e-10, -5.82881e-13, 1.29706e-15),
    12: (0.0, -1.35562e-05, 1.42835e-08, 2.01889e-10, -8.41463e-13, 5.67008e-15),
    13: (0.0, 2.03313e-05, 2.56042e-08, 7.97875e-12, 6.50224e-13, 2.72603e-15),
    23: (0.0, -1.0439e-04, 3.52369e-07, 8.34182e-12, -5.6518e-12, 4.03488e-15),
    24: (0.0, -7.41185e-05, 4.30076e-07, -4.27344e-10, -3.46987e-12, 8.46178e-15),
}  # fmt: skip


def rows(d6, d10, d16, d18, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (40.431, 1.5, (1.72916, 54.67)),  # 1
        (18.851, 8.3, None),
        (206.724, 1.2, (1.497, 81.61)),
        (23.053, 4.75, None),
        (63.842, 3.6, (1.58144, 40.75)),  # 5
        (473.989, d6, None),
        (44.365, 2.6, (1.85025, 30.05)),
        (205.807, 2.3, None),
        (-26.627, 1.0, (1.6516, 58.55)),
        (-57.608, d10, None),  # 10
        (0.0, 1.0, None),  # 11: stop
        (30.005, 5.5, (1.4971, 81.56)),
        (-42.901, 0.2, None),
        (67.771, 1.0, (1.69895, 30.05)),
        (21.567, 8.3, (1.497, 81.61)),  # 15
        (-28.302, d16, None),
        (-225.29, 0.8, (1.48749, 70.44)),
        (20.336, d18, None),
        (28.053, 9.0, (1.497, 81.61)),
        (-25.778, 0.36, None),  # 20
        (-199.876, 1.0, (1.48749, 70.44)),
        (36.384, 5.6, None),
        (-46.528, 1.5, (1.6935, 53.2)),
        (-322.828, d24, None),
        (0.0, 2.5, (1.5168, 64.17)),  # 25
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
