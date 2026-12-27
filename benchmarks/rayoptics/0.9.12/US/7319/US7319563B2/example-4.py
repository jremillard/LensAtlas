"""US7319563B2/example-4: zoom lens, 6 elements, 5.9 to 17.33 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4

POSITIONS = {  # focal length, F-number, d4, d9, d11, d13; F/4 is assumed, no result depends on it
    1: (5.9, 4.0, 16.744, 3.189, 3.962, 0.631795),
    2: (10.03, 4.0, 6.256, 6.728, 4.135, 0.628674),
    3: (17.33, 4.0, 1.418, 15.409, 2.036, 0.599911),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.00722, 2.47566e-04, 4.57964e-06, -1.24877e-07, 1.63209e-09, 8.59814e-15, -1.06852e-14),
    6: (-0.898696, 6.70963e-04, 4.50742e-05, -9.61013e-06, 5.80743e-07, 0.0, 0.0),
    9: (0.0, 3.07029e-03, 3.63863e-04, -2.99534e-05, 1.92812e-06, 0.0, 0.0),
    10: (0.0, -3.51882e-04, 2.9536e-05, -6.8473e-06, 6.65408e-07, -3.57054e-08, 7.79628e-10),
    11: (0.0, -1.06993e-04, -1.66862e-05, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (53.511, 1.5, (1.80431, 40.9)),  # 1
        (5.806, 1.5, None),
        (9.507, 1.8, (1.84666, 23.8)),
        (27.675, d4, None),  # 4: stop
        (0.0, 0.9, None),  # 5
        (5.03, 2.35, (1.80431, 40.9)),
        (-5.078, 0.5, (1.69895, 30)),
        (3.875, 0.9, (1.60602, 57.4)),
        (5.413, d9, None),
        (23.79, 1.5, (1.66547, 55.2)),  # 10
        (-30.771, d11, None),
        (0.0, 2.04, (1.5168, 64.2)),
        (0.0, d13, None),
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
