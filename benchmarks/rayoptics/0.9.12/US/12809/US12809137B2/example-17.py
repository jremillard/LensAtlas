"""US12809137B2/example-17: zoom lens, 11 elements, 12.22 to 25.67 mm, f/5.16 to 7.07. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d6, d8, d17, d19, d21
    1: (12.22, 5.16, 19.91, 4.92, 0.83, 6.94, 16.19),
    2: (17.29, 5.81, 8.93, 3.28, 2.0, 8.36, 18.06),
    3: (25.67, 7.07, 1.88, 0.24, 2.79, 11.68, 22.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.4217097e-04, -1.2216001e-06, 3.1880085e-09, 0.0),
    4: (0.0, 1.5532071e-04, 6.0333283e-07, -1.8864786e-08, 1.9453327e-11),
    5: (0.0, -2.3248836e-04, -7.6012719e-08, -7.4608966e-09, 5.2900039e-11),
    6: (0.0, -2.3986047e-04, -3.1843532e-07, 5.6916655e-09, -1.3581954e-11),
    7: (0.0, -4.1515322e-04, -6.2834472e-06, 3.5115942e-08, -8.4925832e-09),
    8: (0.0, -2.5106257e-04, -3.9302514e-06, 2.9342254e-08, -4.6394777e-09),
    17: (0.0, 1.272656e-04, 8.4938501e-07, -4.6135685e-09, 1.9541e-10),
}  # fmt: skip


def rows(d6, d8, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.7167, 0.9998, (1.48749, 70.24)),  # 1
        (12.5, 4.9355, None),
        (51.2284, 1.7717, (1.54436, 56.03)),
        (11.1388, 5.2755, None),
        (17.7873, 3.5871, (1.66121, 20.35)),  # 5
        (23.5115, d6, None),
        (-23.4204, 2.341, (1.54436, 56.03)),
        (-10.6133, d8, None),
        (0.0, 4.03, None),  # 9: stop
        (11.5345, 2.7887, (1.43875, 94.66)),  # 10
        (-10.9243, 0.4837, (1.883, 39.22)),
        (-649.15, 2.0179, None),
        (-126.4172, 2.009, (1.65412, 39.68)),
        (-11.2655, 0.0574, None),
        (106.4768, 2.3769, (1.52841, 76.45)),  # 15
        (-11.2543, 0.4999, (1.72916, 54.68)),
        (-36.2178, d17, None),
        (-89.6103, 0.4754, (1.77535, 50.31)),
        (16.6187, d19, None),
        (-115.8088, 1.5264, (1.5168, 64.2)),  # 20
        (-41.1177, d21, None),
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
