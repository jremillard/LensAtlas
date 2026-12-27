"""US8643764B2/table-9: zoom lens, 10 elements, 6.05 to 23.47 mm, f/1.83 to 3.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d15, d18
    1: (6.05, 1.83, 32.32, 5.32, 3.53),
    2: (11.89, 2.35, 10.98, 12.4, 5.02),
    3: (23.47, 3.57, 2.33, 32.18, 3.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.30751e-05, -4.90264e-07, 2.49616e-09, -5.98519e-12),
    2: (-0.866, 6.88861e-05, -1.04386e-07, 0.0, 0.0),
    6: (-3.859, -2.73265e-05, -1.72763e-06, 0.0, 0.0),
    7: (0.0, -2.68318e-05, -1.58231e-06, 0.0, 0.0),
    13: (0.0, 3.5192e-05, 6.27719e-07, 0.0, 0.0),
    19: (0.0, -6.43919e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d15, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-282.325, 1.2, (1.85135, 40.1)),  # 1
        (10.755, 5.86, None),
        (22.023, 1.97, (1.94595, 17.98)),
        (43.142, d4, None),
        (0.0, 0.34, None),  # 5: stop
        (25.472, 1.94, (1.7432, 49.34)),
        (-61.633, 0.1, None),
        (8.004, 2.6, (1.816, 46.62)),
        (13.838, 0.72, (1.76182, 26.52)),
        (6.145, 2.1, None),  # 10
        (-100.0, 0.7, (1.69895, 30.13)),
        (13.741, 2.5, (1.51633, 64.14)),
        (-17.837, 0.5, None),
        (0.0, 0.07, (1.59, 30)),
        (0.0, d15, None),  # 15
        (28.33, 2.9, (1.72916, 54.68)),
        (-18.314, 0.7, (1.7552, 27.51)),
        (-77.317, d18, None),
        (25.78, 1.5, (1.58313, 59.38)),
        (69.992, 2.82, None),  # 20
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
