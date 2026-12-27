"""US9519125B2/embodiment-1: zoom lens, 9 elements, 4.45 to 41.9 mm, f/3.2 to 6.48. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d3, d9, d14, d16
    1: (4.45, 3.2, 0.72, 13.69, 3.47, 3.41),
    2: (13.52, 5.16, 6.36, 4.95, 10.92, 3.13),
    3: (41.9, 6.48, 17.51, 0.5, 15.78, 2.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (38.0, -1.60201e-03, 8.17344e-05, -1.87364e-06, 1.66404e-08),
    7: (0.17418, -1.78998e-03, 1.06998e-04, -3.12882e-06, 4.05015e-08),
    10: (-1.11981, -7.39083e-05, 0.0, 0.0, 0.0),
    11: (-2.27722, 2.55157e-04, 3.98185e-07, 2.02987e-06, -6.36162e-07),
    15: (1.0, 1.10759e-03, -1.22767e-04, 5.97778e-06, -1.2761e-07),
    16: (-2.63478, 1.54766e-03, -1.70393e-04, 7.37445e-06, -1.39654e-07),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.289, 0.68, (2.001, 29.13)),  # 1: stop
        (12.15, 3.18, (1.6968, 55.46)),
        (254.678, d3, None),
        (-92.347, 0.5, (1.8061, 40.73)),
        (5.448, 2.01, None),  # 5
        (29.828, 0.55, (1.5312, 56.51)),
        (9.247, 0.1, None),
        (7.942, 1.19, (2.1021, 16.77)),
        (12.469, d9, None),
        (5.075, 1.89, (1.5892, 60.62)),  # 10
        (-12.956, 0.14, None),
        (6.494, 1.19, (1.8061, 33.27)),
        (-19.86, 0.36, (1.8052, 25.46)),
        (3.422, d14, None),
        (30.682, 1.8, (1.5312, 56.51)),  # 15
        (-13.818, d16, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, 0.59, None),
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
