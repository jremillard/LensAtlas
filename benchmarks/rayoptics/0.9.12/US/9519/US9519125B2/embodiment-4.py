"""US9519125B2/embodiment-4: zoom lens, 9 elements, 3.4 to 31.9 mm, f/3.14 to 6.67. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d3, d9, d14, d16
    1: (3.4, 3.14, 0.61, 9.82, 1.96, 2.53),
    2: (10.48, 4.93, 5.75, 3.75, 6.88, 2.47),
    3: (31.9, 6.67, 12.57, 0.5, 11.59, 2.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (4.21652, -6.46395e-03, 3.38221e-04, -7.00717e-06, 4.60746e-08),
    7: (-2.31069, -4.79531e-03, 4.27816e-04, -1.10635e-05, 1.8835e-07),
    10: (-0.53401, 1.07771e-03, 2.42696e-04, 7.04463e-05, 0.0),
    11: (-25.17855, 2.69722e-03, 6.16071e-04, 4.17768e-05, 8.30321e-06),
    15: (38.74433, 1.32269e-03, -3.3187e-04, 2.69343e-05, -1.6519e-06),
    16: (-0.10019, 2.70694e-03, -3.55227e-04, 2.10731e-05, -9.66365e-07),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (13.739, 0.55, (2.001, 29.13)),  # 1: stop
        (9.132, 3.03, (1.6968, 55.46)),
        (181.391, d3, None),
        (-54.344, 0.42, (1.8061, 40.73)),
        (3.97, 1.45, None),  # 5
        (8.457, 0.55, (1.5312, 56.51)),
        (4.87, 0.22, None),
        (5.773, 1.03, (2.1021, 16.77)),
        (8.325, d9, None),
        (3.793, 1.7, (1.5891, 61.25)),  # 10
        (-13.034, 0.31, None),
        (5.414, 1.0, (1.8061, 33.27)),
        (-6.551, 0.35, (1.8052, 25.46)),
        (2.91, d14, None),
        (-40.632, 1.78, (1.5312, 56.51)),  # 15
        (-5.998, d16, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, 0.41, None),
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
