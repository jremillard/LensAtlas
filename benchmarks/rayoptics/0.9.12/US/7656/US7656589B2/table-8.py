"""US7656589B2/table-8: zoom lens, 11 elements, 4.77 to 45.12 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d11, d17, d19, d23; F/4 is assumed, no result depends on it
    1: (4.77, 4.0, 0.6, 15.236, 3.111, 4.669, 0.903978),
    2: (14.72, 4.0, 8.439, 4.659, 5.844, 10.132, 0.907397),
    3: (45.12, 4.0, 20.353, 1.15, 11.997, 5.951, 0.906993),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.0, 1.9e-05, -1.03e-06, -1.96e-08, 7.01e-10),
    7: (-1.0, -3.34e-04, -1.61e-05, 6.73e-07, -9.15e-08),
    15: (-1.0, -1.64e-03, -5.24e-05, -1.12e-05, 4.9e-07),
    20: (-1.0, -7.5e-04, 1e-04, -6e-06, 1.45e-07),
}  # fmt: skip


def rows(d5, d11, d17, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.08, 0.8, (1.84666, 23.8)),  # 1
        (27.817, 3.3, (1.497, 81.6)),
        (-169.179, 0.15, None),
        (21.775, 2.3, (1.72916, 54.7)),
        (50.927, d5, None),  # 5
        (110.873, 1.0, (1.8047, 41)),
        (4.809, 3.13, None),
        (-13.542, 0.6, (1.6968, 55.5)),
        (30.31, 0.282, None),
        (15.194, 1.43, (1.92286, 20.9)),  # 10
        (-76.264, d11, None),  # 11: stop
        (0.0, 0.3, None),
        (4.535, 1.63, (1.48749, 70.4)),
        (90.653, 1.693, None),
        (12.214, 1.5, (1.80359, 40.8)),  # 15
        (-30.559, 0.6, (1.84666, 23.8)),
        (6.998, d17, None),
        (13.311, 1.5, (1.48749, 70.4)),
        (-68.265, d19, None),
        (19.3, 1.0, (1.51443, 63.3)),  # 20
        (97.2, 0.688, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d23, None),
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
