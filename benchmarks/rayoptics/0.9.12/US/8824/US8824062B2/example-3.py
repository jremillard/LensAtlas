"""US8824062B2/example-3: zoom lens, 21 elements, 7.99 to 138.29 mm, f/1.85 to 2.57. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, d8, d19, d22
    1: (7.99, 1.85, 0.76, 47.57, 7.07),
    2: (33.23, 1.85, 33.7, 9.92, 11.78),
    3: (138.29, 2.57, 47.15, 6.96, 1.29),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (3441741.532, -4.3281005e-09, 3.2693908e-09, -1.211459e-09, -9.2443457e-11, -1.0232162e-11, 7.9188096e-14, 5.593292e-15, 1.0423342e-16, 4.1052828e-18, -4.421911e-19, -1.2488797e-21, 4.9509317e-22, -1.0561123e-23, 1.5253828e-26, 2.3132153e-27, -1.8564366e-29, -3.2085302e-31, 4.0665823e-33),
    2: (-0.0786257, -2.9719006e-07, -3.9768425e-07, -2.0990464e-08, 1.4701309e-09, -5.3218774e-11, 3.914726e-12, -3.9178879e-13, 1.4667374e-14, 9.4994335e-17, -1.2033022e-17, -1.7623975e-19, 3.9469282e-21, 6.8293608e-22, -1.4733149e-23, -4.6513406e-25, 1.9241186e-26, -2.1573764e-28, 6.501663e-31),
    7: (-1.0171834, -9.806492e-10, -8.462938e-08, -2.2276016e-09, 1.1600379e-10, -3.0621416e-13, 1.2255314e-13, -7.9954556e-15, 1.6740142e-16, 3.3439125e-19, 8.4617985e-21, -1.6897703e-20, 1.0325474e-21, -1.0616159e-23, -9.5135143e-25, 2.9761234e-26, 5.7235116e-29, -1.2878619e-29, 1.4076695e-31),
    8: (-8.0378813, 6.8435247e-11, 5.1482428e-10, 1.2350871e-10, 5.3976774e-12, 7.4396328e-13, 1.1621566e-14, -7.282432e-16, 1.0413072e-16, -2.3477575e-18, -4.6788662e-20, 2.6680742e-21, 1.1800639e-23, 2.5890775e-25, -1.4921559e-25, 3.2515467e-27, 7.7025431e-29, -3.4181202e-30, 3.2764429e-32),
}  # fmt: skip


def rows(d8, d19, d22):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (73931.7835, 1.85, (1.72825, 28.5)),  # 1
        (73.566, 11.254, None),
        (105.9394, 10.782, (1.433871, 95.2)),
        (-256.3628, 7.322, None),
        (76.6528, 15.044, (1.433871, 95.2)),  # 5
        (-138.5098, 0.12, None),
        (47.3994, 6.135, (1.729157, 54.7)),
        (96.5029, d8, None),
        (52.82, 0.8, (2.0033, 28.3)),
        (13.3169, 4.831, None),  # 10
        (-49.2531, 0.8, (1.882997, 40.8)),
        (44.2249, 0.0, None),
        (44.2249, 5.975, (1.808095, 22.8)),
        (-14.9706, 0.8, (1.834807, 42.7)),
        (75.2016, 0.151, None),  # 15
        (29.3858, 4.324, (1.669979, 39.3)),
        (-32.56, 0.0, None),
        (-32.56, 0.8, (1.882997, 40.8)),
        (-266.4241, d19, None),
        (-28.0676, 2.949, (1.846609, 23.8)),  # 20
        (-16.3517, 0.8, (1.816, 46.6)),
        (-183.2018, d22, None),
        (0.0, 1.683, None),  # 23: stop
        (-1092.8889, 3.511, (1.816, 46.6)),
        (-41.2137, 0.12, None),  # 25
        (61.6009, 6.659, (1.51633, 64.1)),
        (-29.5692, 1.2, (1.882997, 40.8)),
        (-98.0549, 34.66, None),
        (-137.1313, 3.741, (1.517417, 52.4)),
        (-35.9861, 2.91, None),  # 30
        (35.5118, 4.691, (1.48749, 70.2)),
        (-1651.5867, 1.2, (1.8061, 33.3)),
        (24.64, 0.801, None),
        (23.9799, 8.707, (1.496999, 81.5)),
        (-25.291, 1.2, (1.882997, 40.8)),  # 35
        (-138.8889, 0.12, None),
        (51.3415, 4.064, (1.595509, 39.2)),
        (-107.2742, 0.0, None),
        (0.0, 33.0, (1.608589, 46.4)),
        (0.0, 13.2, (1.516329, 64.1)),  # 40
        (0.0, 10.402, None),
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
