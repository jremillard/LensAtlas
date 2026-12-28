"""US7180542B2/embodiment-3: zoom lens, 11 elements, 5 to 24 mm, f/3.4 to 3.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d8, d13, d19, d23, d27
    1: (5.0, 3.4, 0.74, 13.355, 5.119, 4.994, 2.700881),
    2: (15.0, 3.24, 10.218, 3.877, 2.05, 8.062, 2.703653),
    3: (24.0, 3.24, 13.125, 0.97, 3.574, 6.539, 2.703701),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, 2.0471287e-03, -5.2314206e-05, 1.8678759e-06),
    10: (0.0, 1.6370282e-03, -7.7909254e-06, 3.2476408e-06),
    20: (0.0, -1.0543001e-04, 2.8497046e-06, -1.7276234e-09),
}  # fmt: skip


def rows(d8, d13, d19, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (88.454, 0.85, (1.84666, 23.82)),  # 1
        (14.917, 2.188, None),
        (0.0, 11.6, (1.84666, 23.78)),
        (0.0, 0.1, None),
        (32.241, 3.208, (1.6228, 56.88)),  # 5
        (-25.25, 0.1, None),
        (18.784, 2.4, (1.58913, 61.11)),
        (164.159, d8, None),
        (-28.564, 0.8, (1.522, 52.2)),
        (7.627, 2.166, None),  # 10
        (-4.799, 0.75, (1.7545, 51.57)),
        (-335.53, 1.71, (1.84666, 23.82)),
        (-10.446, d13, None),
        (0.0, 0.43, None),  # 14: stop
        (14.447, 1.52, (1.834, 37.34)),  # 15
        (756.167, 6.581, None),
        (11.27, 2.841, (1.48749, 70.44)),
        (-9.12, 0.85, (1.84666, 23.82)),
        (55.732, d19, None),
        (8.963, 0.95, (1.84506, 23.66)),  # 20
        (6.451, 0.943, None),
        (8.132, 3.188, (1.54072, 47.2)),
        (-16.953, d23, None),
        (0.0, 1.3, (1.5168, 64.2)),
        (0.0, 0.6, None),  # 25
        (0.0, 0.7, (1.5168, 64.2)),
        (0.0, d27, None),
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
