"""US9052495B2/example-3: zoom lens, 17 elements, 27.85 to 37.5 mm, f/3.06 to 3.1. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20

POSITIONS = {  # focal length, F-number, d10, d12, d19, d29
    1: (27.85, 3.06, 7.75, 30.9, 1.0, 1.0),
    2: (32.85, 3.08, 3.21, 16.79, 17.13, 3.53),
    3: (37.5, 3.1, 3.33, 1.0, 30.94, 5.39),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.540289, 2.07793e-06, 1.42372e-09, -1.07505e-12, 1.42901e-15),
    5: (0.0, 1.42402e-08, 0.0, 3.44398e-14, -6.78266e-18),
    6: (0.0, -4.36955e-08, 0.0, -8.29705e-14, -1.35653e-16),
    19: (-0.0121961, -1.08345e-07, 3.50399e-10, -1.52346e-12, 1.80738e-15),
}  # fmt: skip


def rows(d10, d12, d19, d29):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (54.544, 2.0, (1.51742, 52.4)),  # 1
        (34.054, 5.36, None),
        (59.011, 2.0, (1.51633, 64.1)),
        (30.637, 15.77, None),
        (-92.638, 2.0, (1.6404, 18.9)),  # 5
        (64.362, 17.8, None),
        (97.336, 9.72, (1.6355, 23.9)),
        (-91.502, 0.15, None),
        (256.347, 2.0, (1.69895, 30.1)),
        (68.749, d10, None),  # 10
        (85.766, 4.19, (1.84666, 23.9)),
        (170.41, d12, None),
        (116.171, 4.24, (1.84666, 23.9)),
        (1184.915, 20.84, None),
        (-48.877, 2.0, (1.738, 32.3)),  # 15
        (60.833, 6.84, (1.48749, 70.2)),
        (-94.919, 0.15, None),
        (235.878, 5.97, (1.6779, 54.9)),
        (-53.191, d19, None),
        (0.0, 13.72, None),  # 20: stop
        (51.507, 6.63, (1.7552, 27.5)),
        (-31.436, 2.84, (1.834, 37.2)),
        (34.136, 22.3, None),
        (-151.679, 10.6, (1.497, 81.5)),
        (-29.13, 0.15, None),  # 25
        (-34.042, 2.0, (1.8044, 39.6)),
        (-52.678, 1.98, None),
        (64.582, 10.7, (1.497, 81.5)),
        (-171.703, d29, None),
        (174.618, 2.0, (1.85026, 32.3)),  # 30
        (39.979, 13.42, (1.56907, 71.3)),
        (-167.332, 5.05, None),
        (0.0, 50.0, (1.51633, 64.1)),
        (0.0, 0.0, None),
        (0.0, 36.0, (1.6968, 55.5)),  # 35
        (0.0, 2.92, None),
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
