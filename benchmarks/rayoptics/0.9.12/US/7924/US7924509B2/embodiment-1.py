"""US7924509B2/embodiment-1: zoom lens, 10 elements, 1 to 9.42 mm, f/3.58 to 5.79. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d10, d16, d18, d20
    1: (1.0, 3.58, 0.079, 2.499, 0.541, 1.189, 0.182604),
    2: (2.101, 4.38, 1.394, 1.18, 1.006, 1.508, 0.181714),
    3: (9.42, 5.79, 4.346, 0.056, 3.103, 0.528, 0.182285),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.35472e-02, -3.64466e-02, 1.51641e-02, -2.20023e-03),
    7: (-0.8858, 1.3854e-01, 5.59594e-02, -1.75884e-02, -5.35794e-02),
    10: (0.0, -4.49927e-02, -6.53602e-03, -3.44701e-03, 1.5578e-02),
    12: (-0.5974, -8.92823e-03, 9.30879e-02, -3.81389e-01, 7.77461e-01),
    17: (6.5825, -2.70797e-02, -2.54666e-02, 1.1332e-02, -2.38724e-02),
    18: (0.0, 9.13264e-04, -2.13113e-02, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (6.5315, 0.226, (1.84666, 23.83)),  # 1
        (4.5115, 0.74, (1.497, 81.6)),
        (32.5526, 0.034, None),
        (6.0493, 0.456, (1.755, 52.3)),
        (23.2039, d5, None),  # 5
        (9.6836, 0.18, (1.85135, 40.1)),
        (1.0206, 0.557, None),
        (38.331, 0.079, (1.618, 63.39)),
        (1.9169, 0.332, (2.00178, 19.32)),
        (5.0807, d10, None),  # 10
        (0.0, 0.09, None),  # 11: stop
        (1.0195, 0.521, (1.7433, 49.22)),
        (0.0, 0.09, (1.76182, 26.61)),
        (0.9781, 0.072, None),
        (3.4011, 0.239, (1.56384, 60.83)),  # 15
        (-1.9726, d16, None),
        (3.1029, 0.365, (1.55332, 71.67)),
        (-225.5158, d18, None),
        (0.0, 0.21, (1.5168, 64.2)),
        (0.0, d20, None),  # 20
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
