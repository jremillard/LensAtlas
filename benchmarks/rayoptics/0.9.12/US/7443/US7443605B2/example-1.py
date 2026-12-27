"""US7443605B2/example-1: zoom lens, 8 elements, 5.8 to 29.01 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, d2, d8, d14, d16, d18; F/4 is assumed, no result depends on it
    1: (5.8, 4.0, 0.8, 25.375, 5.336, 3.75, 1.107805),
    2: (13.0, 4.0, 7.733, 9.832, 9.091, 5.65, 1.103796),
    3: (29.01, 4.0, 14.685, 1.5, 19.414, 7.097, 1.111624),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -5.38745e-04, 1.76624e-05, -3.13459e-07, 2.17359e-09),
    6: (0.0, -6.33175e-04, 2.01662e-05, -3.90436e-07, 2.98778e-09),
    12: (0.0, -4.9119e-04, -1.39572e-05, 7.33839e-08, -1.05199e-08),
    15: (0.0, -3.48885e-05, 1.62275e-06, -6.48592e-08, 8.94698e-10),
}  # fmt: skip


def rows(d2, d8, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (31.937, 3.0, (1.72916, 54.68)),  # 1
        (1056.095, d2, None),
        (52.752, 1.0, (1.8061, 33.27)),
        (8.041, 4.5, None),
        (-118.668, 0.8, (1.665564, 54.76)),  # 5
        (12.368, 0.658, None),
        (15.125, 2.3, (1.846664, 23.78)),
        (277.268, d8, None),  # 8: stop
        (0.0, 0.9, None),
        (7.763, 1.8, (1.72916, 54.68)),  # 10
        (313.927, 1.642, None),
        (10.871, 1.9, (1.665564, 54.76)),
        (-165.351, 0.7, (1.846664, 23.78)),
        (6.158, d14, None),
        (14.542, 2.15, (1.804313, 40.87)),  # 15
        (-685.647, d16, None),
        (0.0, 2.1, (1.516798, 64.2)),
        (0.0, d18, None),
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
