"""US12574644B2/example-7: zoom lens, 15 elements, 20.61 to 67.91 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent

POSITIONS = {  # focal length, F-number, d3, d11, d14, d22, d26, d28, d29
    1: (20.61, 4.12, 0.8, 19.24, 8.01, 3.44, 13.92, 14.51, -0.029754),
    2: (36.05, 4.12, 13.0, 9.31, 4.74, 2.34, 18.29, 24.53, 0.011251),
    3: (67.91, 4.12, 32.49, 2.0, 2.93, 2.3, 20.14, 39.01, 0.014375),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.0238e-05, -3.17228e-07, 1.41243e-09, -3.91512e-12),
    7: (0.0, 2.24112e-05, -3.19988e-07, 1.16417e-09, -3.60639e-12),
    13: (0.0, -1.25167e-05, 4.26745e-08, 5.22711e-12, 0.0),
    14: (0.0, -4.80651e-06, 5.00659e-08, 1.8417e-10, -2.21615e-13),
    21: (0.0, -3.09834e-05, 4.05707e-09, -9.65635e-11, 0.0),
    22: (0.0, 2.05093e-05, -4.07156e-08, -1.75395e-10, 0.0),
    25: (0.0, 7.06252e-06, -1.27692e-07, 2.4313e-10, 0.0),
    26: (0.0, 1.29028e-05, -1.06178e-07, 2.1729e-10, 0.0),
}  # fmt: skip


def rows(d3, d11, d14, d22, d26, d28, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (69.298, 1.7, (1.94595, 18)),  # 1
        (57.006, 7.45, (1.64, 60.2)),
        (835.904, d3, None),
        (312.067, 1.3, (1.7725, 49.6)),
        (14.7, 7.95, None),  # 5
        (-59.488, 1.3, (1.85135, 40.1)),
        (-500.0, 0.2, None),
        (67.968, 3.51, (1.85478, 24.8)),
        (-55.349, 1.47, None),
        (-26.244, 1.0, (1.61997, 63.9)),  # 10
        (-98.154, d11, None),
        (0.0, 1.5, None),  # 12: stop
        (27.61, 4.26, (1.6935, 53.2)),
        (72.458, d14, None),
        (21.103, 1.5, (1.93486, 33.3)),  # 15
        (13.928, 5.25, (1.497, 81.6)),
        (80.672, 2.25, None),
        (-71.782, 1.0, (1.87267, 26.4)),
        (158.656, 2.47, (1.56354, 52.5)),
        (-55.238, 0.26, None),  # 20
        (27.854, 5.9, (1.4971, 81.6)),
        (-22.458, d22, None),
        (-55.316, 1.63, (1.94595, 18)),
        (-36.692, 1.22, None),
        (-81.287, 1.0, (1.76802, 49.2)),  # 25
        (32.006, d26, None),
        (-62.487, 1.0, (1.84666, 23.8)),
        (-83.559, d28, None),
        (0.0, d29, None),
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
