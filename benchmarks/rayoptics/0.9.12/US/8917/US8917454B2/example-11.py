"""US8917454B2/example-11: zoom lens, 5 elements, 7 to 28 mm, f/4.22 to 7.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d11
    1: (7.0, 4.22, 26.76, 2.86),
    2: (28.0, 7.79, 1.17, 21.5),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (9.000009, 2.7797989e-03, -7.0927256e-04, 1.5554406e-04, 2.7664452e-05, -1.5716891e-05, -1.5930601e-06, 7.3200338e-07, 2.4344416e-08, -1.7387413e-08, 1.070776e-09),
    2: (-0.1762249, 4.6199875e-04, 2.0662827e-03, -1.1090094e-03, 4.0254109e-04, -7.1966746e-05, -2.3516701e-06, 8.5409849e-07, 7.0911798e-08, 1.9258827e-08, -4.669391e-09),
    4: (-1.2442424, 4.9021538e-04, -1.3875019e-03, 6.0136043e-04, -1.3060073e-04, -1.5805307e-06, 3.9790636e-06, -2.1432287e-08, -4.3636041e-08, -1.2628192e-08, 1.8612073e-09),
    6: (-5.8759924, -3.0445469e-04, 3.9176131e-03, -1.213284e-03, 2.78631e-04, 3.2988551e-05, -8.8628231e-06, -1.1309385e-05, 2.7039231e-06, 0.0, 0.0),
    8: (-0.1657688, -4.4806395e-04, 1.3016736e-05, 1.009779e-03, -4.2265893e-04, -1.3097307e-04, 1.2659375e-05, 3.8618766e-05, -7.8285013e-06, 0.0, 0.0),
    9: (-1.7976375, -6.6226672e-04, 2.0516362e-03, 5.0188737e-04, -4.9277472e-04, -4.9804775e-05, 2.7058725e-05, 1.8822019e-05, -2.3384312e-06, 0.0, 0.0),
    10: (-2.4390174, 1.1041831e-03, -8.4111592e-04, 9.365562e-05, -1.8539442e-05, -2.3775369e-05, -1.0942142e-05, -2.0196156e-06, 4.8954146e-06, 0.0, 0.0),
    11: (-3.003133, 1.9031572e-03, -1.5724317e-03, 2.0688653e-04, -8.4212052e-06, -2.038031e-05, -4.903987e-06, 1.6041111e-06, 1.4746402e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (291.3887, 1.5, (1.53389, 56)),  # 1
        (5.6, 2.34, None),
        (10.9544, 1.88, (1.60595, 27)),
        (21.6343, d4, None),
        (0.0, 0.4, None),  # 5: stop
        (6.2626, 2.9, (1.53389, 56)),
        (-11.4022, 0.15, None),
        (-17.9967, 1.48, (1.60595, 27)),
        (13.2556, 3.63, None),
        (-11.0159, 1.4, (1.53389, 56)),  # 10
        (-8.4313, d11, None),
        (0.0, 0.8, (1.5168, 64.2)),
        (0.0, 9.6, None),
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
