"""US8988587B2/example-1: zoom lens, 8 elements, 2.42 to 9.6 mm, f/1.24 to 2.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d7, d11, d15
    1: (2.42, 1.24, 26.78, 10.66, 1.01, 1.5),
    2: (3.28, 1.36, 16.25, 9.52, 1.01, 2.64),
    3: (9.6, 2.34, 3.06, 1.17, 0.97, 11.03),
}

ASPHERES = {  # surface: K, A5, A6, A7, A8, A9
    8: (-4.86347, -3.83751e-05, 0.0, -8.23925e-07, 0.0, 0.0),
    9: (0.0, -3.5895e-05, 0.0, -7.62751e-07, 0.0, 6.23432e-09),
}  # fmt: skip


def rows(d6, d7, d11, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.22, 1.05, (1.883, 40.8)),  # 1
        (11.602, 7.26, None),
        (-194.256, 0.75, (1.804, 46.6)),
        (11.451, 2.89, None),
        (15.219, 2.09, (2.10205, 16.8)),  # 5
        (23.855, d6, None),
        (0.0, d7, None),  # 7: stop
        (15.43, 1.8, (1.72903, 54)),
        (42.433, 0.23, None),
        (12.499, 3.18, (1.788, 47.4)),  # 10
        (-62.547, d11, None),
        (14.356, 0.7, (2.10205, 16.8)),
        (7.168, 1.27, None),
        (37.943, 1.54, (1.66672, 48.3)),
        (-17.888, d15, None),  # 15
        (-105.464, 0.83, (1.51633, 64.1)),
        (-37.259, 1.55, None),
        (0.0, 2.24, (1.51633, 64.1)),
        (0.0, 3.66, None),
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
                coefs=[0.0, 0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
print(json.dumps(out))
