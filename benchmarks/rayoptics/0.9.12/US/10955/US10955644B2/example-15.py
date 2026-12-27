"""US10955644B2/example-15: zoom lens, 28 elements, 191.06 to 489.52 mm, f/5.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, d5, d10, d21, d24
    1: (191.06, 5.72, 31.06, 71.94, 11.11, 13.35),
    2: (299.72, 5.72, 64.9, 36.96, 11.31, 14.3),
    3: (489.52, 5.72, 97.98, 1.5, 5.5, 22.49),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.0, -4.31228e-06, -3.97179e-09, -5.30871e-12),
    21: (0.0, 1.69811e-06, -4.0933e-09, 7.45483e-13),
}  # fmt: skip


def rows(d5, d10, d21, d24):
    """Surfaces 1 to 48: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (194.227, 8.85, (1.48749, 70.23)),  # 1
        (-790.562, 0.4, None),
        (143.773, 3.0, (1.72047, 34.71)),
        (87.588, 11.84, (1.43875, 94.66)),
        (603.838, d5, None),  # 5
        (595.03, 2.5, (1.48749, 70.23)),
        (44.876, 7.5, (1.84666, 23.78)),
        (59.624, 6.41, None),
        (-116.653, 1.8, (1.72916, 54.68)),
        (365.411, d10, None),  # 10
        (52.695, 7.43, (1.744, 44.78)),
        (859.06, 0.75, None),
        (32.12, 9.26, (1.497, 81.54)),
        (-338.501, 2.0, (1.734, 51.47)),
        (28.322, 7.58, None),  # 15
        (63.344, 2.0, (1.85478, 24.8)),
        (33.798, 10.0, (1.497, 81.54)),
        (61.134, 4.93, None),
        (0.0, 4.0, None),  # 19: stop
        (30.816, 7.52, (1.497, 81.54)),  # 20
        (-72.746, d21, None),
        (-2050.395, 1.0, (1.72916, 54.68)),
        (31.112, 2.0, (1.85478, 24.8)),
        (35.983, d24, None),
        (323.835, 1.2, (1.7552, 27.51)),  # 25
        (60.394, 0.36, None),
        (80.909, 4.2, (1.51633, 64.14)),
        (-48.975, 3.0, None),
        (426.502, 2.8, (1.85478, 24.8)),
        (-54.309, 1.0, (1.59282, 68.63)),  # 30
        (46.43, 2.29, None),
        (-85.808, 1.0, (1.7725, 49.6)),
        (50.295, 3.0, None),
        (50.867, 3.7, (1.673, 38.15)),
        (-183.323, 5.26, None),  # 35
        (15.08, 5.91, (1.48749, 70.23)),
        (-66.979, 0.21, None),
        (53.422, 0.9, (1.497, 81.54)),
        (21.184, 3.25, None),
        (-38.458, 0.9, (1.881, 40.14)),  # 40
        (19.625, 6.0, (1.65412, 39.68)),
        (-11.985, 0.9, (1.881, 40.14)),
        (21.48, 0.82, None),
        (29.898, 3.2, (1.738, 32.26)),
        (-37.992, 4.2, None),  # 45
        (39.283, 6.0, (1.738, 32.26)),
        (-63.358, 1.5, (1.8081, 22.76)),
        (77.12, 28.75, None),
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
