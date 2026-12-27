"""US11194137B2/data-1: zoom lens, 12 elements, 5.3 to 9.51 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d7, d15, d17, d22
    1: (5.3, 3.5, 14.45, 0.9, 5.18, 11.09),
    2: (9.51, 3.5, 1.0, 2.3, 3.78, 16.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, 8.52216e-06, -1.06178e-06, 1.05133e-09, -1.85188e-10),
    22: (0.0, 2.46601e-06, -3.76847e-08, 1.71654e-11, 1.36759e-12),
}  # fmt: skip


def rows(d7, d15, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.058, 1.7, (1.76385, 48.5)),  # 1
        (9.802, 11.16, None),
        (-181.057, 0.9, (1.7725, 49.6)),
        (18.735, 1.93, None),
        (43.989, 0.7, (1.5927, 35.3)),  # 5
        (9.278, 4.13, (1.7876, 23.4)),
        (39.195, d7, None),
        (0.0, 0.5, None),
        (20.023, 0.5, (1.90366, 31.3)),
        (6.478, 3.44, (1.6668, 33)),  # 10
        (-45.131, 1.81, None),
        (0.0, 4.07, None),  # 12: stop
        (23.643, 0.5, (1.90315, 29.8)),
        (7.074, 4.61, (1.7725, 49.6)),
        (-14.898, d15, None),  # 15
        (-313.488, 0.4, (1.7725, 49.6)),
        (17.486, d17, None),
        (-118.257, 1.8, (1.5927, 35.3)),
        (-53.165, 0.2, None),
        (24.339, 6.62, (1.72342, 38)),  # 20
        (-15.487, 0.7, (1.7876, 23.4)),
        (1042.853, d22, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
