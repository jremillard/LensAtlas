"""US9086562B2/example-6: zoom lens, 13 elements, 28.84 to 72.75 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d3, d12, d22, d24, d26
    1: (28.84, 4.12, 1.2, 14.49, 7.578, 4.267, 25.086),
    2: (46.0, 4.12, 9.989, 8.026, 4.907, 6.939, 34.384),
    3: (72.75, 4.12, 14.305, 1.5, 2.0, 9.845, 51.941),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 6.8108e-06, -5.7195e-08, 1.8479e-10, -2.5225e-13),
    11: (0.0, 2.1365e-05, 6.9001e-08, -1.6842e-10, 3.645e-12),
    13: (0.0, -8.1564e-06, -5.5404e-08, 2.1681e-10, -3.8413e-12),
    14: (0.0, -4.1785e-06, -6.961e-08, 2.5169e-10, -3.0975e-12),
    21: (0.0, -9.7456e-06, 2.5936e-08, 1.2365e-11, -1.3988e-12),
    22: (0.0, 1.4533e-05, -1.7531e-08, 2.3724e-10, -2.1936e-12),
    24: (0.0, -4.5516e-06, 8.1942e-09, 1.2006e-10, -1.0893e-13),
}  # fmt: skip


def rows(d3, d12, d22, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.281, 1.8, (1.85505, 23.78)),  # 1
        (27.888, 11.5, (1.59489, 68.62)),
        (260.211, d3, None),
        (-3219.046, 0.08, (1.5529, 45)),
        (-61635.696, 1.2, (1.7469, 49.22)),  # 5
        (12.797, 5.397, None),
        (57.197, 0.9, (1.80932, 39.64)),
        (28.006, 2.103, None),
        (41.176, 3.468, (1.85505, 23.78)),
        (-49.452, 0.329, None),  # 10
        (-33.398, 0.9, (1.81081, 40.73)),
        (-156.144, d12, None),
        (185.038, 2.384, (1.59412, 67.02)),
        (-40.649, 2.5, None),
        (0.0, 1.5, None),  # 15: stop
        (20.649, 2.323, (1.59489, 68.62)),
        (52.032, 2.89, None),
        (-119.316, 1.735, (1.91048, 31.31)),
        (16.855, 3.788, (1.56605, 60.83)),
        (-225.547, 5.913, None),  # 20
        (43.004, 5.067, (1.6998, 55.46)),
        (-26.269, d22, None),
        (524.309, 0.8, (1.59412, 67.02)),
        (25.353, d24, None),
        (0.0, 0.8, (1.51872, 64.2)),  # 25
        (0.0, d26, None),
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
