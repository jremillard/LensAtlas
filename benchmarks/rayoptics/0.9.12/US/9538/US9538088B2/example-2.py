"""US9538088B2/example-2: zoom lens, 16 elements, 16.48 to 77.6 mm, f/3.6 to 4.63. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d18, d25, d27, d29
    1: (16.48, 3.6, 0.8, 12.291, 4.659, 4.879, 4.942, 14.319),
    2: (46.73, 4.4, 18.588, 3.816, 1.233, 3.081, 6.74, 36.946),
    3: (77.6, 4.63, 31.094, 1.5, 0.8, 2.4, 7.421, 46.074),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.2782e-05, 8.3224e-09, -4.5531e-10, 1.7153e-12),
    7: (0.0, 6.0932e-06, 1.578e-07, -1.5242e-10, 0.0),
    14: (0.0, -6.2287e-07, 1.0187e-08, 1.181e-11, 4.7617e-13),
    19: (0.0, -4.9922e-05, -4.6357e-08, 3.0773e-10, 4.1301e-12),
    20: (0.0, -2.3256e-06, -1.4588e-07, 8.7115e-10, 0.0),
    27: (0.0, -1.4279e-05, -2.2288e-07, 5.955e-10, -1.1196e-11),
}  # fmt: skip


def rows(d5, d12, d18, d25, d27, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (65.265, 1.5, (1.84666, 23.78)),  # 1
        (47.862, 4.9, (1.497, 81.61)),
        (265.054, 0.1, None),
        (44.7, 4.54, (1.48749, 70.44)),
        (195.729, d5, None),  # 5
        (106.23, 1.4, (1.88202, 37.22)),
        (11.948, 5.45, None),
        (-29.099, 0.8, (1.59349, 67)),
        (16.079, 3.37, (1.84666, 23.78)),
        (-86.499, 1.59, None),  # 10
        (-16.604, 0.85, (1.91082, 35.25)),
        (-25.767, d12, None),
        (0.0, 0.5, None),  # 13: stop
        (28.394, 2.18, (1.83441, 37.29)),
        (206.156, 0.25, None),  # 15
        (25.044, 4.87, (1.497, 81.61)),
        (-14.559, 0.8, (1.91082, 35.25)),
        (-172.078, d18, None),
        (42.645, 3.32, (1.8061, 40.73)),
        (-23.173, 0.25, None),  # 20
        (-750.0, 0.85, (1.91082, 35.25)),
        (13.694, 4.4, (1.48749, 70.44)),
        (-35.63, 1.0, None),
        (27.571, 2.02, (1.59349, 67)),
        (135.889, d25, None),  # 25
        (-788.952, 1.0, (1.59201, 67.02)),
        (15.161, d27, None),
        (30.313, 2.49, (1.56732, 42.84)),
        (100.0, d29, None),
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
