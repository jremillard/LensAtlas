"""US12748289B2/example-2: zoom lens, 12 elements, 36.066 to 67.931 mm, f/4.84 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d9, d17, d21
    1: (36.066, 4.84, 22.619, 2.062, 4.882),
    2: (49.461, 5.3, 10.563, 3.337, 13.563),
    3: (67.931, 5.77, 1.47, 4.883, 24.954),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    13: (0.0, 1.2894697e-04, -1.9157405e-06, -5.4548703e-07, 9.9605706e-08, -1.5444211e-08, 1.0067884e-09, -2.585455e-11),
    14: (0.0, 1.6815912e-04, -3.987921e-06, 3.8433489e-07, -9.0228037e-08, 8.5412426e-09, -5.0227346e-10, 7.2931536e-12),
}  # fmt: skip


def rows(d9, d17, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (41.01322, 1.85, (1.74, 28.3)),  # 1
        (24.32746, 3.829, None),
        (54.22078, 1.5, (1.58313, 59.37)),
        (20.93596, 5.878, None),
        (-371.47191, 1.01, (1.51742, 52.43)),  # 5
        (21.26359, 5.68, (1.91082, 35.25)),
        (201.03756, 3.078, None),
        (-59.57656, 1.029, (1.48749, 70.44)),
        (-193.21632, d9, None),
        (0.0, 1.292, None),  # 10: stop
        (18.56917, 4.933, (1.497, 81.61)),
        (-41.16804, 2.621, None),
        (-20.63867, 1.0, (1.58313, 59.38)),
        (-35.83396, 3.952, None),
        (325.50755, 1.0, (1.744, 44.79)),  # 15
        (19.85611, 5.434, (1.497, 81.61)),
        (-19.33201, d17, None),
        (118.65126, 1.0, (1.48749, 70.44)),
        (29.73613, 14.109, None),
        (-20.52482, 1.5, (1.74, 28.3)),  # 20
        (-39.7167, d21, None),
        (208.75166, 5.125, (1.84666, 23.78)),
        (-135.57356, 18.777, None),
        (0.0, 2.85, (1.5168, 64.2)),
        (0.0, 1.129, None),  # 25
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
print(json.dumps(out))
