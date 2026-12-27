"""US8405918B2/embodiment-3: zoom lens, 6 elements, 5.15 to 21.06 mm, f/3.05 to 6.86. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (5.15, 3.05, 15.318, 4.084, 2.978),
    2: (10.41, 4.33, 5.671, 9.574, 2.531),
    3: (21.06, 6.86, 0.7, 19.508, 2.156),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, -1.52102e-04, -5e-06, 4.609524e-08, -7.22871e-09),
    4: (-1.0, -4.08076e-04, -4e-06, -1.766526e-07, -3.566716e-09),
    9: (-1.0, -6.1747e-03, -6.51564e-04, 6.3e-05, -7e-06),
    10: (-1.0, -2.58122e-03, -4.20533e-04, 6.5e-05, -3e-06),
    11: (-1.0, 6.77123e-04, -1.07281e-04, 7e-06, -1.367443e-07),
    12: (-1.0, 1.33929e-03, -1.53386e-04, 9e-06, -1.775684e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-372.44, 0.6, (1.64, 60.2)),  # 1
        (6.3209, 2.115, None),
        (10.8782, 1.52, (1.63219, 23)),
        (19.0713, d4, None),
        (0.0, -0.3, None),  # 5: stop
        (5.248, 2.521, (1.88047, 40.1)),
        (-6.8961, 0.7, (1.75211, 25.1)),
        (6.572, 0.7, None),
        (6.6271, 0.663, (1.5247, 56.2)),
        (5.8709, d10, None),  # 10
        (33.233, 1.6, (1.5247, 56.2)),
        (-12.8449, d12, None),
        (0.0, 0.1, (1.45847, 67.8)),
        (0.0, 0.0, None),
        (0.0, 0.5, (1.56883, 56)),  # 15
        (0.0, 0.6, None),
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
