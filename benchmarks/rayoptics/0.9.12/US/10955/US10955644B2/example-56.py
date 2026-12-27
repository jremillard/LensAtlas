"""US10955644B2/example-56: zoom lens, 28 elements, 179.4 to 495.28 mm, f/5.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, d5, d10, d21, d24
    1: (179.4, 5.79, 13.79, 48.78, 16.83, 6.98),
    2: (303.19, 5.79, 71.91, 33.26, 11.95, 13.24),
    3: (495.28, 5.79, 100.76, 1.5, 5.49, 28.62),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.0, -4.35494e-06, -3.52224e-09, 2.85782e-12),
    21: (0.0, 1.94045e-06, -2.72541e-09, 5.17297e-12),
}  # fmt: skip


def rows(d5, d10, d21, d24):
    """Surfaces 1 to 48: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (201.62, 8.85, (1.48749, 70.23)),  # 1
        (-773.957, 0.4, None),
        (149.928, 3.0, (1.72047, 34.71)),
        (89.527, 11.59, (1.43875, 94.66)),
        (678.553, d5, None),  # 5
        (369.96, 2.2, (1.48749, 70.23)),
        (42.213, 6.91, (1.84666, 23.78)),
        (56.569, 12.45, None),
        (-111.11, 1.8, (1.72916, 54.68)),
        (416.091, d10, None),  # 10
        (46.022, 7.08, (1.744, 44.78)),
        (241.991, 1.33, None),
        (32.132, 9.27, (1.497, 81.54)),
        (-272.923, 2.01, (1.734, 51.47)),
        (27.349, 3.94, None),  # 15
        (50.953, 2.0, (1.85478, 24.8)),
        (30.906, 4.97, (1.497, 81.54)),
        (53.513, 3.91, None),
        (0.0, 4.0, None),  # 19: stop
        (30.646, 10.0, (1.497, 81.54)),  # 20
        (-74.277, d21, None),
        (958.752, 1.0, (1.72916, 54.68)),
        (32.782, 2.0, (1.85478, 24.8)),
        (35.714, d24, None),
        (-1485.787, 1.22, (1.7552, 27.51)),  # 25
        (51.583, 2.84, None),
        (55.24, 4.5, (1.51633, 64.14)),
        (-57.664, 3.0, None),
        (-367.327, 2.8, (1.85478, 24.8)),
        (-55.187, 1.0, (1.59282, 68.63)),  # 30
        (37.006, 2.21, None),
        (-106.091, 1.0, (1.7725, 49.6)),
        (87.825, 3.0, None),
        (60.683, 3.7, (1.673, 38.15)),
        (-98.565, 1.01, None),  # 35
        (14.358, 5.52, (1.48749, 70.23)),
        (-85.924, 0.48, None),
        (54.751, 1.0, (1.497, 81.54)),
        (21.673, 3.23, None),
        (-41.768, 0.9, (1.881, 40.14)),  # 40
        (14.24, 6.15, (1.673, 38.15)),
        (-11.684, 0.9, (1.881, 40.14)),
        (19.483, 1.21, None),
        (27.24, 3.44, (1.72047, 34.71)),
        (-39.227, 3.17, None),  # 45
        (37.187, 6.0, (1.738, 32.26)),
        (-194.34, 1.5, (1.8081, 22.76)),
        (76.125, 26.75, None),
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
