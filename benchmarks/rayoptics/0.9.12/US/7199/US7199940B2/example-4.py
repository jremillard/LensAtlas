"""US7199940B2/example-4: zoom lens, 14 elements, 7.3 to 48.7 mm, f/2.9 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d11, d18, d23, d25, d29
    1: (7.3, 2.9, 1.8, 24.6785, 3.3239, 6.3759, 2.6222, 1.000032),
    2: (24.0, 3.9, 17.8458, 8.2615, 1.5579, 15.2556, 5.0974, 1.000468),
    3: (48.7, 4.8, 25.5276, 3.2, 1.5, 24.6538, 4.1067, 1.001002),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.3, 1.0988e-06, -7.2334e-07, 1.1607e-08, -1.247e-10),
    19: (0.0, -1.0498e-04, -4.3631e-07, 1.7227e-08, -4.441e-10),
}  # fmt: skip


def rows(d5, d11, d18, d23, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (57.0839, 1.2, (1.85026, 32.35)),  # 1
        (31.9927, 8.25, (1.49782, 82.52)),
        (229.0922, 0.1, None),
        (32.5008, 5.5, (1.62041, 60.29)),
        (180.758, d5, None),  # 5
        (348.6512, 2.25, (1.79668, 45.37)),
        (8.4204, 6.76, None),
        (-22.6529, 0.9, (1.51633, 64.14)),
        (13.9142, 0.3, None),
        (14.8081, 3.2, (1.84666, 23.78)),  # 10
        (137.4384, d11, None),
        (35.9124, 0.9, (1.801, 34.96)),
        (18.8088, 2.5, (1.49782, 82.52)),
        (-31.7991, 1.2, None),
        (0.0, 1.2, None),  # 15: stop
        (10.444, 3.6, (1.60562, 43.73)),
        (-10.6282, 1.8, (1.72342, 37.95)),
        (15.3008, d18, None),
        (40.4812, 2.85, (1.79668, 45.37)),
        (-12.7297, 0.2, None),  # 20
        (-37.4296, 3.0, (1.49782, 82.52)),
        (-8.154, 1.0, (1.801, 34.96)),
        (63.958, d23, None),
        (19.8524, 2.6, (1.51633, 64.14)),
        (1344.6027, d25, None),  # 25
        (0.0, 2.76, (1.5168, 64.2)),
        (0.0, 1.441, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d29, None),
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
