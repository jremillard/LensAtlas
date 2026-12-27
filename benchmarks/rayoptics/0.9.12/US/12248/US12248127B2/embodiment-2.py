"""US12248127B2/embodiment-2: zoom lens, 12 elements, 24.719 to 43.645 mm, f/2.91. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d9, d15, d17, d23
    1: (24.719, 2.91, 23.636, 12.6, 2.435, 6.108, 13.0),
    2: (33.901, 2.91, 11.183, 6.233, 2.238, 6.305, 20.573),
    3: (43.645, 2.91, 3.853, 1.737, 2.553, 5.99, 26.992),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -1.27379e-05, -1.06984e-08, -8.12515e-11, 6.82657e-13, -2.30405e-15),
    22: (0.0, -1.22699e-04, 1.55487e-07, 3.44562e-10, -1.12741e-12, 1.6643e-14),
    23: (0.0, -1.00224e-04, 2.67618e-07, -8.68046e-11, 1.90506e-14, 3.72873e-15),
}  # fmt: skip


def rows(d6, d9, d15, d17, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.855, 1.6, (1.72916, 54.67)),  # 1
        (22.331, 9.3, None),
        (-305.021, 1.2, (1.497, 81.61)),
        (33.148, 4.54, None),
        (28.96, 3.0, (1.84666, 23.78)),  # 5
        (38.886, d6, None),
        (29.665, 1.0, (1.83481, 42.72)),
        (17.416, 5.6, (1.618, 63.39)),
        (264.044, d9, None),
        (0.0, 1.0, None),  # 10: stop
        (35.221, 3.9, (1.59349, 67)),
        (3482.55, 0.59, None),
        (32.402, 1.0, (1.64769, 33.84)),
        (16.844, 7.4, (1.497, 81.61)),
        (-49.342, d15, None),  # 15
        (188.613, 0.8, (1.6968, 55.46)),
        (18.246, d17, None),
        (44.715, 6.895, (1.7725, 49.62)),
        (-22.886, 0.48, None),
        (-29.688, 1.0, (1.54814, 45.82)),  # 20
        (43.522, 5.4, None),
        (-62.525, 1.8, (1.80604, 40.74)),
        (-203.845, d23, None),
        (0.0, 2.5, (1.5168, 64.17)),
        (0.0, 1.0, None),  # 25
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
