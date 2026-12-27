"""US7301711B2/table-3: zoom lens, 19 elements, 16.48 to 43.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d5, d17, d24, d32; F/4 is assumed, no result depends on it
    1: (16.48, 4.0, 2.6, 20.01, 5.48, 39.116166),
    2: (28.0, 4.0, 17.01, 9.55, 3.19, 51.143422),
    3: (43.7, 4.0, 31.39, 4.1, 2.0, 62.752791),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 1.2887e-05, -2.2251e-08, 5.1021e-11),
    20: (0.0, -4.4374e-07, 1.6548e-08, -1.187e-11),
    30: (0.0, -1.7062e-05, -1.0719e-08, -2.4695e-11),
}  # fmt: skip


def rows(d5, d17, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (141.163, 2.4, (1.84666, 23.8)),  # 1: stop
        (80.809, 5.95, (1.713, 53.9)),
        (303.814, 0.2, None),
        (61.686, 4.44, (1.7725, 49.6)),
        (108.51, d5, None),  # 5
        (53.312, 0.1, (1.527, 43.7)),
        (43.123, 1.5, (1.83481, 42.7)),
        (13.72, 5.3, None),
        (77.012, 1.3, (1.83481, 42.7)),
        (35.138, 2.46, None),  # 10
        (-117.435, 1.3, (1.83481, 42.7)),
        (52.81, 0.31, None),
        (29.421, 3.38, (1.7552, 27.5)),
        (-79.722, 1.47, None),
        (-25.013, 1.2, (1.804, 46.6)),  # 15
        (50.159, 2.81, (1.80518, 25.4)),
        (-57.066, d17, None),
        (58.296, 3.68, (1.497, 81.6)),
        (-215.716, 0.2, None),
        (29.453, 0.1, (1.52972, 42.7)),  # 20
        (29.239, 7.72, (1.48749, 70.2)),
        (-46.01, 2.1, None),
        (-28.147, 1.4, (1.834, 37.2)),
        (155.954, d24, None),
        (48.595, 7.02, (1.497, 81.6)),  # 25
        (-39.282, 0.49, None),
        (72.399, 4.83, (1.48749, 70.2)),
        (-55.265, 1.2, (1.80518, 25.4)),
        (-371.641, 3.86, None),
        (-4232.536, 0.2, (1.52972, 42.7)),  # 30
        (-145.374, 2.98, (1.7725, 49.6)),
        (-56.372, d32, None),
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
