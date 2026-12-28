"""US20180284478A1/example-1: zoom lens, 27 elements, 103.005 to 388.028 mm, f/4.12 to 6.49.
RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d6, d19, d35, d37, d41, d43
    1: (103.0054, 4.12033, 1, 19.4767, 17.5845, 22.1439, 11.7, 1.09447),
    2: (199.9222, 5.17059, 49, 14.3942, 10.9731, 21.3971, 24.1407, 0.97213),
    3: (388.0283, 6.49059, 76.6317, 3.8806, 2, 20, 45.0246, 1.05519),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    36: (0.0, -8.12688e-06, 1.14467e-07, 7.22357e-10, -1.59277e-11),
    37: (0.0, -1.07383e-05, 8.3178e-08, 1.93598e-09, -2.9651e-11),
}  # fmt: skip


def rows(d6, d19, d35, d37, d41, d43):
    """Surfaces 1 to 43: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (100.0616, 2.2, (1.8061, 33.3)),  # 1
        (67.502, 0.5, None),
        (67.1971, 8.23, (1.497, 81.6)),
        (894.4175, 0.2, None),
        (187.1693, 3.6043, (1.437, 95)),  # 5
        (10935.1513, d6, None),
        (66.6848, 3.7416, (1.78472, 25.7)),
        (-239.6911, 0.01, (1.56732, 42.8)),
        (-239.6911, 1.3, (1.54814, 45.8)),
        (53.0134, 19.184, None),  # 10
        (0.0, 1.8, None),  # 11: stop
        (-269.0192, 0.8, (1.84666, 23.8)),
        (49.4185, 0.01, (1.56732, 42.8)),
        (49.4185, 2.2056, (1.51742, 52.1)),
        (817.6637, 2.969, None),  # 15
        (-45.5655, 1.7535, (1.8061, 33.3)),
        (-29.4118, 0.01, (1.56732, 42.8)),
        (-29.4118, 0.8, (1.51823, 59)),
        (82.2355, d19, None),
        (37.0822, 5.0273, (1.497, 81.6)),  # 20
        (-47.1614, 0.4, None),
        (61.0564, 4.758, (1.56732, 42.8)),
        (-30.549, 0.01, (1.56732, 42.8)),
        (-30.549, 0.8, (1.90366, 31.3)),
        (1854.0849, 2.0, None),  # 25
        (-55.9984, 0.8, (1.83481, 42.7)),
        (21.467, 0.01, (1.56732, 42.8)),
        (21.467, 5.0902, (1.69895, 30)),
        (-121.9845, 23.1416, None),
        (151.9625, 4.3715, (1.51742, 52.1)),  # 30
        (-30.7129, 0.2, None),
        (48.5219, 4.9539, (1.51823, 59)),
        (-30.6232, 0.01, (1.56732, 42.8)),
        (-30.6232, 0.8, (1.90366, 31.3)),
        (-172.1256, d35, None),  # 35
        (63.9012, 0.8, (1.4971, 81.6)),
        (18.3641, d37, None),
        (-46.4624, 0.8, (1.618, 63.4)),
        (18.7815, 0.01, (1.56732, 42.8)),
        (18.7815, 3.5948, (1.6727, 32.2)),  # 40
        (1456.4843, d41, None),
        (0.0, 4.2, (1.5168, 64.2)),
        (0.0, d43, None),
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
