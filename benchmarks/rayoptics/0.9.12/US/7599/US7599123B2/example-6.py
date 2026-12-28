"""US7599123B2/example-6: zoom lens, 11 elements, 18.5 to 53.4 mm, f/3.65 to 5.91. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d7, d10, d14, d19
    1: (18.5, 3.65, 28.375, 1.683, 13.736, 38.618288),
    2: (34.97, 3.65, 8.244, 8.198, 7.162, 51.230745),
    3: (53.4, 5.91, 1.722, 13.271, 2.148, 65.950456),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.3525e-05, 3.5515e-08, 1.1918e-11, 2.1618e-13),
    8: (-1.0, -3.4451e-06, -1.112e-08, -5.4552e-11, -1.3487e-13),
}  # fmt: skip


def rows(d7, d10, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (85.011, 2.0, (1.5168, 64.12)),  # 1
        (16.0, 0.1, (1.55389, 38.09)),
        (13.602, 8.4, None),
        (292.137, 1.0, (1.5168, 64.12)),
        (30.436, 1.2, None),  # 5
        (24.214, 2.9, (1.78472, 25.68)),
        (39.056, d7, None),
        (22.229, 4.0, (1.58913, 61.18)),
        (-22.229, 1.0, (1.78472, 25.68)),
        (-46.548, d10, None),  # 10
        (0.0, 1.0, None),  # 11: stop
        (-53.27, 2.0, (1.79504, 28.69)),
        (-17.938, 0.9, (1.71999, 50.24)),
        (49.018, d14, None),
        (-326.255, 2.9, (1.5168, 64.12)),  # 15
        (-23.868, 0.1, None),
        (72.921, 4.9, (1.5168, 64.12)),
        (-14.233, 1.0, (1.64769, 33.79)),
        (-65.879, d19, None),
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
