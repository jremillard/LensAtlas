"""US8896929B2/example-2: zoom lens, 13 elements, 1 to 1.8 mm, f/1.61 to 1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d10, d13, d15, d22, d28
    1: (1.0, 1.61, 1.2005, 1.0076, 0.2256, 0.2869, 0.0102, 0.00025),
    2: (1.342, 1.76, 0.6492, 0.826, 0.1457, 0.6479, 0.4621, 0.000258),
    3: (1.8, 1.89, 0.2945, 0.2547, 0.2263, 1.1025, 0.8529, 0.000265),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.85967, 1.47046e-03, 1.52715e-02, -5.6539e-04, 3.76739e-04),
    4: (0.01161, -1.23694e-02, 1.52645e-02, 6.00972e-03, -1.92719e-04),
}  # fmt: skip


def rows(d6, d10, d13, d15, d22, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (2.0221, 0.1763, (1.71299, 53.87)),  # 1: stop
        (1.3133, 0.2991, None),
        (2.2259, 0.1011, (1.53039, 55.25)),
        (1.303, 0.5548, None),
        (-3.0992, 0.0788, (1.48749, 70.23)),  # 5
        (3.0992, d6, None),
        (-31.1628, 0.2523, (1.834, 37.16)),
        (-4.4861, 0.0151, None),
        (3.0715, 0.203, (1.834, 37.16)),
        (24.0709, d10, None),  # 10
        (2.483, 0.3946, (1.51633, 64.14)),
        (-2.483, 0.0709, (1.68893, 31.07)),
        (3.5058, d13, None),
        (3.3997, 0.2526, (1.834, 37.16)),
        (-4.5295, d15, None),  # 15
        (1.7595, 0.0633, (1.84666, 23.78)),
        (1.1299, 0.3127, None),
        (-0.8721, 0.0662, (1.84666, 23.78)),
        (2.3465, 0.4042, (1.62041, 60.29)),
        (-1.3349, 0.0101, None),  # 20
        (10.0107, 0.3257, (1.80518, 25.42)),
        (-2.2438, d22, None),
        (3.7228, 0.3154, (1.6779, 55.34)),
        (-4.7154, 0.5131, None),
        (0.0, 1.2126, (1.51633, 64.14)),  # 25
        (0.0, 0.0, None),
        (0.0, 0.1617, (1.45858, 67.6)),
        (0.0, d28, None),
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
print(json.dumps(out))
