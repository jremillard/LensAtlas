"""US8411370B2/embodiment-5: zoom lens, 13 elements, 4.78 to 85.6 mm, f/3.24 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d17, d20, d23
    1: (4.78, 3.24, 0.35, 17.65, 6.8, 3.391, 4.72),
    2: (15.91, 4.17, 13.712, 6.952, 3.048, 10.626, 7.745),
    3: (85.6, 5.77, 27.775, 0.45, 0.7, 23.196, 5.016),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.39144e-04, -4.75395e-06, -9.09618e-08, 1.4512e-09),
    7: (0.0, -1.80011e-04, 1.40828e-05, 1.43241e-07, -1.38184e-08),
    10: (-2.33597, -6.7567e-04, 2.81089e-05, -5.23368e-07, 0.0),
    11: (0.0, -9.62886e-04, 2.52024e-05, -8.81277e-07, 9.10039e-09),
    15: (0.0, -6.1804e-04, -8.14747e-06, -1.0301e-06, 0.0),
    21: (0.0, -4.40212e-05, 3.15897e-06, -1.19731e-07, 2.1577e-09),
}  # fmt: skip


def rows(d5, d11, d17, d20, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (57.839, 1.0, (1.84666, 23.78)),  # 1
        (33.06, 4.63, (1.497, 81.608)),
        (-142.539, 0.15, None),
        (27.031, 2.72, (1.72916, 54.674)),
        (60.77, d5, None),  # 5
        (80.266, 0.3, (1.8208, 42.706)),
        (6.525, 2.824, None),
        (-20.632, 0.45, (1.755, 52.321)),
        (9.135, 0.25, None),
        (7.116, 1.74, (2.0017, 19.324)),  # 10
        (16.8, d11, None),
        (0.0, 0.0, None),  # 12: stop
        (6.302, 1.467, (1.497, 81.608)),
        (-106.451, 1.65, None),
        (11.208, 1.2, (1.7433, 49.326)),  # 15
        (-40.604, 0.4, (1.8061, 33.269)),
        (7.642, d17, None),
        (25.797, 1.433, (1.72, 43.69)),
        (-13.8, 0.35, (1.84666, 23.778)),
        (-39.659, d20, None),  # 20
        (14.66, 1.595, (1.6935, 53.201)),
        (-63.308, 0.4, (1.7495, 35.041)),
        (40.0, d23, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 1.0, None),  # 25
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
