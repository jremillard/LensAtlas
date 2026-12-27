"""US7755844B2/embodiment-7: zoom lens, 15 elements, 9.05 to 42.62 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d3, d11, d19, d24, d34; F/4 is assumed, no result depends on it
    1: (9.05, 4.0, 1.3, 18.9195, 3.9807, 2.5, 0.48555),
    2: (22.4, 4.0, 12.3036, 6.1037, 2.4112, 17.6487, 0.482234),
    3: (34.0, 4.0, 18.6313, 2.9808, 1.9273, 27.8723, 0.481511),
    4: (42.62, 4.0, 20.8845, 1.553, 1.6912, 35.6432, 0.481916),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.232, 1.0761e-04, 1.7701e-07, -8.8827e-10, 2.5485e-11),
    19: (-0.9063, -1.7276e-04, -1.3855e-06, -5.9996e-10, -1.0375e-10),
    21: (1.4717, 1.9998e-04, 7.3189e-07, -7.8792e-10, 6.2713e-11),
}  # fmt: skip


def rows(d3, d11, d19, d24, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.4533, 1.2, (1.92286, 20.88)),  # 1
        (29.0069, 5.5, (1.48749, 70.23)),
        (489.4798, d3, None),
        (89.0331, 1.0, (1.80139, 45.45)),
        (9.6169, 4.5, None),  # 5
        (-67.8578, 0.85, (1.7725, 49.6)),
        (18.0501, 0.16, None),
        (17.4015, 3.26, (1.8081, 22.76)),
        (-81.8064, 1.32, None),
        (-18.6515, 0.85, (1.755, 52.32)),  # 10
        (-27.9049, d11, None),
        (0.0, 0.5, None),  # 12: stop
        (17.411, 2.2, (1.618, 63.33)),
        (-31.1768, 0.81, None),
        (192.8475, 2.25, (1.497, 81.54)),  # 15
        (-11.1665, 0.8, (1.883, 40.76)),
        (-92.2409, 1.75, None),
        (-8.9137, 0.94, (1.80139, 45.45)),
        (-11.8427, d19, None),
        (39.0489, 2.55, (1.61881, 63.85)),  # 20
        (-14.9553, 0.5, None),
        (15.4273, 3.12, (1.603, 65.44)),
        (-20.0198, 0.83, (1.7725, 49.6)),
        (12.7347, d24, None),
        (27.06, 2.64, (1.497, 81.54)),  # 25
        (3898.5057, 1.05, None),
        (572.0621, 0.85, (1.7432, 49.34)),
        (65.733, 7.83, None),
        (0.0, 1.0, (1.5168, 64.12)),
        (0.0, 1.5, None),  # 30
        (0.0, 1.87, (1.5168, 64.12)),
        (0.0, 0.4, None),
        (0.0, 0.7, (1.5168, 64.12)),
        (0.0, d34, None),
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
