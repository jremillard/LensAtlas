"""US9063322B2/example-5: zoom lens, 12 elements, 5.689 to 56.886 mm, f/3.14 to 5.94. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d10, d16, d21
    1: (5.689, 3.14, 1.0, 13.676, 2.939, 1.0),
    2: (17.989, 4.56, 10.255, 6.945, 3.245, 5.466),
    3: (56.886, 5.94, 18.519, 0.8, 4.941, 6.011),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -3.8405e-03, -1.3958e-04, -7.6842e-06, -4.932e-07),
    15: (0.0, -2.8694e-03, -7.2667e-05, -4.8401e-06, -3.809e-07),
    17: (0.0, -2.9115e-03, -5.0751e-04, 2.5973e-04, -4.5429e-05),
    18: (0.0, -5.269e-03, -7.2145e-04, 3.0111e-04, -5.2736e-05),
}  # fmt: skip


def rows(d5, d10, d16, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (71.86945, 1.0, (2.00069, 25.46)),  # 1
        (32.948799, 3.5, (1.5924, 68.4)),
        (-68.211814, 0.1, None),
        (20.559494, 2.5, (1.5924, 68.4)),
        (56.240868, d5, None),  # 5
        (-79.80588, 0.6, (1.816, 46.57)),
        (6.302445, 2.0, None),
        (-34.357275, 0.6, (1.883, 40.8)),
        (6.186877, 2.2, (1.84666, 23.78)),
        (-142.743023, d10, None),  # 10
        (5.149811, 2.2, (1.51823, 58.96)),
        (-8.212405, 0.6, (2.00069, 25.46)),
        (-27.729317, 0.2, None),
        (19.570955, 1.0, (1.50957, 56.36)),
        (-10.367415, 0.8, None),  # 15
        (0.0, d16, None),  # 16: stop
        (138.106936, 1.6, (1.50957, 56.36)),
        (-5.65798, 0.4, None),
        (-3.311469, 0.6, (1.883, 40.8)),
        (5.778462, 1.6, (1.61293, 36.96)),  # 20
        (-9.492001, d21, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, 2.5, None),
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
