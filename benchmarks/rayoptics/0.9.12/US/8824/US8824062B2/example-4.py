"""US8824062B2/example-4: zoom lens, 20 elements, 8.14 to 140.87 mm, f/1.85 to 2.66. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, d6, d17, d20
    1: (8.14, 1.85, 0.18, 44.21, 7.47),
    2: (33.86, 1.85, 31.46, 8.1, 12.3),
    3: (140.87, 2.66, 44.16, 6.9, 0.8),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (-1864034.76, 1.8649329e-09, 3.3842531e-08, -1.7883095e-10, -2.6014162e-10, -1.4137801e-11, 1.67006e-13, 1.1529961e-14, 7.258969e-17, 4.8170255e-19, -3.6942684e-19, 3.6534054e-21, -3.8119511e-23, 2.6773459e-24, -2.3144358e-26, 9.8136162e-29, -1.6374964e-29, 3.9890072e-31, -3.0836638e-33),
    2: (-0.4820224, -6.5337185e-08, -4.8552459e-07, 7.5972612e-08, -1.7220108e-08, 1.9206569e-09, -1.1770201e-10, 3.9220239e-12, -7.1071158e-14, 1.3954497e-15, -4.1700719e-17, -1.91806e-19, 3.4079837e-20, 1.8252856e-22, -1.857001e-23, -3.0089692e-25, 1.2227463e-26, 2.4150396e-30, -1.4867336e-30),
    3: (0.0491594, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0489624, 6.491399e-10, -4.5415466e-07, 1.7648217e-09, 2.5059298e-11, 4.748324e-13, -1.3972165e-14, -4.4008327e-16, 3.5993526e-17, -1.2695144e-18, 5.2428578e-20, -1.8500573e-21, 1.6419129e-23, 9.1629985e-25, -1.343464e-26, -7.6690849e-28, 2.7618306e-29, -3.4190693e-31, 1.5068724e-33),
    5: (-0.6224109, 8.1913907e-11, -1.8476134e-07, -4.3350111e-09, 1.5025076e-10, 1.9030059e-12, 1.3822279e-13, -1.0283831e-14, 1.0142978e-16, 8.2349309e-18, -2.1780895e-19, -5.6997331e-21, 2.1343089e-22, 3.9536497e-24, -1.187379e-25, -4.4223628e-27, 1.3258759e-28, -3.6299671e-32, -1.6408449e-32),
    6: (-7.348327, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d17, d20):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (19250.0713, 1.85, (1.84666, 23.8)),  # 1
        (119.1805, 21.019, None),
        (108.0924, 17.081, (1.433871, 95.2)),
        (-92.4908, 0.12, None),
        (39.3325, 10.432, (1.569075, 71.3)),  # 5
        (192.6981, d6, None),
        (55.9655, 1.473, (2.0033, 28.3)),
        (13.4603, 4.572, None),
        (-58.154, 0.8, (1.882997, 40.8)),
        (25.7664, 0.341, None),  # 10
        (29.0351, 5.83, (1.808095, 22.8)),
        (-17.7549, 1.084, (1.834807, 42.7)),
        (143.3328, 0.12, None),
        (27.6905, 4.912, (1.669979, 39.3)),
        (-25.4056, 0.343, None),  # 15
        (-28.1562, 0.8, (1.882997, 40.8)),
        (168.8279, d17, None),
        (-27.8881, 2.983, (1.846609, 23.8)),
        (-15.8448, 0.822, (1.816, 46.6)),
        (-167.9113, d20, None),  # 20
        (0.0, 1.705, None),  # 21: stop
        (3415.6848, 4.025, (1.816, 46.6)),
        (-35.8061, 0.12, None),
        (53.1101, 6.581, (1.51633, 64.1)),
        (-29.4083, 1.2, (1.882997, 40.8)),  # 25
        (-212.1084, 37.616, None),
        (-72.8182, 3.22, (1.517417, 52.4)),
        (-32.2461, 0.525, None),
        (34.7906, 4.254, (1.48749, 70.2)),
        (263.3223, 1.321, (1.8061, 33.3)),  # 30
        (22.1962, 0.956, None),
        (23.1843, 8.596, (1.496999, 81.5)),
        (-23.1807, 1.2, (1.882997, 40.8)),
        (-133.3979, 2.328, None),
        (61.3626, 6.44, (1.595509, 39.2)),  # 35
        (-49.744, 0.0, None),
        (0.0, 33.0, (1.608589, 46.4)),
        (0.0, 13.2, (1.516329, 64.1)),
        (0.0, 9.979, None),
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
