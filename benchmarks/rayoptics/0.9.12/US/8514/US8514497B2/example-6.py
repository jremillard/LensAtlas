"""US8514497B2/example-6: zoom lens, 5 elements, 5.15 to 14.61 mm, f/3.46 to 5.76. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (5.15, 3.46, 10.64, 6.44, 1.002161),
    2: (9.88, 4.61, 3.0, 9.81, 0.991626),
    3: (14.61, 5.76, 0.3, 13.17, 0.999376),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.54342e-04, 4.89477e-07, 3.77782e-07, -6.13793e-09),
    5: (-1.76777, 5.42742e-03, 4.23089e-04, -7.92812e-05, 1.52723e-05),
    6: (0.0, 2.47308e-03, 7.79563e-04, -2.17598e-04, 2.93527e-05),
    8: (-0.0139105, 4.29239e-03, 3.58741e-04, 4.10427e-05, 6.0976e-05),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (147.55, 0.8, (2.095, 29.4)),  # 1: stop
        (5.966, 1.41, None),
        (10.52, 1.4, (2.10225, 16.8)),
        (29.393, d4, None),
        (3.467, 1.6, (1.6968, 55.5)),  # 5
        (-22.657, 0.08, None),
        (20.81, 0.8, (1.84666, 23.8)),
        (4.178, 0.51, None),
        (-6.301, 0.8, (1.48749, 70.2)),
        (-4.842, d10, None),  # 10
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d12, None),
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
