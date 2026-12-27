"""USRE39899E/example-10: zoom lens, 10 elements, 3.634 to 10.687 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d10, d11, d16, d18; F/4 is assumed, no result depends on it
    1: (3.634, 4.0, 0.56, 6.89, 4.43, 1.66, 4.058543),
    2: (6.338, 4.0, 4.1, 3.35, 2.65, 2.46, 5.029425),
    3: (10.687, 4.0, 6.61, 0.84, 0.76, 2.7, 6.694912),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -2.7229e-04, -2.67214e-05, 3.52082e-06, -1.72643e-07),
    17: (0.0, -6.98015e-04, 8.08033e-05, -1.17442e-05, 6.68163e-07),
}  # fmt: skip


def rows(d5, d10, d11, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.537, 0.84, (1.84666, 23.78)),  # 1
        (17.128, 1.92, (1.7725, 49.6)),
        (41.101, 0.11, None),
        (17.177, 2.25, (1.60311, 60.64)),
        (64.686, d5, None),  # 5
        (21.366, 0.56, (1.8061, 40.92)),
        (4.013, 2.78, None),
        (-19.517, 0.53, (1.59551, 39.24)),
        (4.45, 2.1, (1.80518, 25.42)),
        (34.83, d10, None),  # 10
        (0.0, d11, None),  # 11: stop
        (11.333, 2.15, (1.58913, 61.3)),
        (-15.421, 0.11, None),
        (6.624, 2.81, (1.7725, 49.6)),
        (-9.336, 0.51, (1.74077, 27.79)),  # 15
        (4.319, d16, None),
        (8.127, 2.81, (1.58913, 61.3)),
        (-13.55, d18, None),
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
