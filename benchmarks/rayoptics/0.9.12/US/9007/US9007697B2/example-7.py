"""US9007697B2/example-7: zoom lens, 4 elements, 6.83 to 19.32 mm, f/4.06 to 6.25. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d9
    1: (6.83, 4.06, 20.0, 5.65),
    2: (19.32, 6.25, 1.72, 14.8),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-10.7780633, -3.428775e-03, 4.0029165e-03, -8.5764331e-04, 8.2086269e-05, -3.4960467e-08, -6.9980109e-07, 4.9719397e-09, 5.4826365e-29, 5.4738384e-10, -9.316006e-11),
    2: (-1.4996645, -5.9826274e-03, 6.0064687e-03, -1.5230887e-03, 1.9098931e-04, 1.702734e-05, -1.0766751e-06, -9.1139825e-07, -1.441992e-08, 1.2871048e-08, 9.775745e-10),
    3: (-2.3403884, -1.6143319e-03, 5.0451395e-04, -3.4183912e-04, 1.1146784e-04, -1.1830129e-05, -1.1912659e-06, -3.6922285e-07, 9.9000919e-09, 7.640842e-09, 1.1573077e-09),
    4: (-1.9413769, -6.9413781e-05, -1.4215029e-03, 4.5928562e-04, -3.7661431e-05, -2.6559468e-05, 6.8011956e-07, 6.3641757e-07, 7.2490547e-09, -4.591111e-09, -2.6347093e-10),
    6: (-6.0839983, 4.8461663e-05, 3.6470332e-03, -9.9229056e-05, -2.1064551e-04, -3.723176e-05, 1.4618282e-05, 6.7879963e-07, -4.8376254e-07, 0.0, 0.0),
    8: (-11.0, 1.6689299e-03, -2.6497715e-03, 1.6954148e-03, 1.2861164e-04, -3.8650275e-05, -2.3045334e-05, 8.5284758e-07, 1.5223326e-06, 0.0, 0.0),
    9: (-3.8192836, 1.2263102e-03, 3.8200541e-03, 9.0671334e-04, -1.7064198e-04, -3.5444649e-06, 6.4585099e-06, 4.7698737e-06, -1.333019e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 11: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-22.4371, 1.1, (1.49023, 57.5)),  # 1
        (6.57, 2.29, None),
        (6.8084, 1.67, (1.63355, 23.6)),
        (9.7661, d4, None),
        (0.0, 0.4, None),  # 5: stop
        (5.6, 3.2, (1.49023, 57.5)),
        (-7.8503, 0.32, None),
        (-6.2454, 1.2, (1.63355, 23.6)),
        (-19.3121, d9, None),
        (0.0, 0.8, (1.5168, 64.2)),  # 10
        (0.0, 7.43, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
