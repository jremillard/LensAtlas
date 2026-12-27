"""US7307797B2/embodiment-6: zoom lens, 12 elements, 5.72 to 54.91 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d14, d20, d22, d27; F/4 is assumed, no result depends on it
    1: (5.72, 4.0, 1.907, 20.3013, 6.9473, 8.7132, 1.088386),
    2: (17.78, 4.0, 11.0972, 7.3686, 10.535, 18.0582, 1.049923),
    3: (54.91, 4.0, 20.8191, 1.5, 20.0138, 14.4466, 1.092712),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-2.5004, 1.3852e-04, 1.9875e-06, -3.6336e-08, 1.9112e-09),
    18: (0.0, -2.0999e-04, -1.7665e-06, -1.4733e-07, 3.11e-09),
    21: (-0.27652, -3.4717e-05, 7.8066e-07, -3.0819e-08, 5.2779e-10),
}  # fmt: skip


def rows(d5, d14, d20, d22, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (43.235, 1.0, (1.84666, 23.78)),  # 1
        (26.81, 4.7, (1.497, 81.61)),
        (0.0, 0.15, None),
        (26.098, 3.1, (1.7725, 49.65)),
        (85.264, d5, None),  # 5
        (85.264, 0.65, (1.83481, 42.72)),
        (6.2, 3.504, None),
        (0.0, 4.5, (1.62299, 58.17)),
        (0.0, 4.5, (1.62299, 58.17)),
        (0.0, 0.524, None),  # 10
        (-14.854, 0.72, (1.66547, 55.18)),
        (27.893, 0.297, None),
        (138.643, 2.0, (1.84666, 23.78)),
        (-18.386, d14, None),  # 14: stop
        (0.0, 1.8, None),  # 15
        (10.312, 2.0, (1.8061, 40.73)),
        (243.603, 2.472, None),
        (11.465, 2.0, (1.66547, 55.18)),
        (-15.089, 0.6, (1.80518, 25.46)),
        (7.416, d20, None),  # 20
        (11.951, 1.7, (1.51443, 63.28)),
        (27.633, d22, None),
        (13.7, 2.3, (1.6968, 55.48)),
        (-13.7, 0.6, (1.7552, 27.52)),
        (-30.837, 0.5, None),  # 25
        (0.0, 0.9, (1.5168, 64.2)),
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
