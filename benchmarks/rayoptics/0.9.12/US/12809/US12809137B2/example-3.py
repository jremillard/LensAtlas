"""US12809137B2/example-3: zoom lens, 9 elements, 13.4 to 22.78 mm, f/5.12 to 5.93. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d6, d15, d17
    1: (13.4, 5.12, 22.21, 1.46, 22.56),
    2: (18.95, 5.59, 9.53, 3.01, 24.68),
    3: (22.78, 5.93, 4.35, 4.01, 26.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4.3733536e-05, -9.9772455e-07, 4.9400215e-09, 0.0),
    4: (0.0, 4.850541e-06, -1.2096654e-06, -2.8986034e-08, 1.6417486e-10),
    5: (0.0, -1.4179706e-04, -1.2463577e-06, -1.6206553e-08, 1.9092893e-10),
    6: (0.0, -1.2747392e-04, -1.0039121e-06, 1.0187453e-08, -1.7909059e-11),
    7: (0.0, -3.5017847e-04, -8.7598411e-06, 1.9675551e-07, -2.7924194e-08),
    8: (0.0, -2.4506721e-04, -9.2559332e-06, 2.9448744e-07, -2.5936909e-08),
    15: (0.0, 1.1469235e-04, 5.8915653e-07, -1.1854134e-08, 1.9541e-10),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.7557, 0.9998, (1.48749, 70.24)),  # 1
        (14.918, 5.1212, None),
        (67.5307, 1.5924, (1.54436, 56.03)),
        (10.6538, 6.3817, None),
        (-65.7745, 3.5923, (1.66121, 20.35)),  # 5
        (-44.6192, d6, None),
        (-72.8305, 1.4005, (1.54436, 56.03)),
        (-13.7318, 0.0498, None),
        (0.0, 5.0068, None),  # 9: stop
        (7.7442, 1.7598, (1.43875, 94.66)),  # 10
        (312.6557, 0.45, (1.76385, 48.49)),
        (10.512, 4.821, None),
        (17.5355, 4.7602, (1.52841, 76.45)),
        (-8.7599, 0.7502, (1.72916, 54.68)),
        (-13.3586, d15, None),  # 15
        (81.3638, 0.7498, (1.816, 46.62)),
        (14.5664, d17, None),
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
