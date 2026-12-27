"""US9519125B2/embodiment-5: zoom lens, 9 elements, 4.46 to 41.81 mm, f/3.21 to 6.44. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d3, d9, d14, d16
    1: (4.46, 3.21, 0.74, 13.63, 3.35, 3.64),
    2: (15.59, 5.29, 8.77, 4.71, 11.43, 2.96),
    3: (41.81, 6.44, 17.62, 0.5, 15.6, 2.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (23.16597, -1.79845e-03, 8.88597e-05, -2.84253e-06, 3.9103e-08),
    7: (0.93655, -2.20077e-03, 1.12369e-04, -4.34248e-06, 6.98431e-08),
    10: (-0.68085, -3.88143e-04, -1.66182e-05, 3.00298e-06, 0.0),
    11: (-9.14387, -8.20471e-06, 1.84169e-05, -8.33389e-06, 1.54209e-06),
    15: (9.43049, 1.1065e-03, -1.15778e-04, 5.13457e-06, -1.05355e-07),
    16: (0.36135, 1.6649e-03, -1.55401e-04, 6.10836e-06, -1.09916e-07),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.292, 0.68, (2.001, 29.13)),  # 1: stop
        (12.161, 3.2, (1.6968, 55.46)),
        (252.159, d3, None),
        (-86.956, 0.5, (1.8061, 40.73)),
        (5.429, 2.0, None),  # 5
        (23.553, 0.66, (1.5312, 56.51)),
        (8.671, 0.1, None),
        (8.243, 1.23, (2.1021, 16.77)),
        (13.234, d9, None),
        (5.072, 1.92, (1.5892, 60.62)),  # 10
        (-13.443, 0.12, None),
        (6.427, 1.2, (1.8061, 33.27)),
        (-17.825, 0.36, (1.8052, 25.46)),
        (3.411, d14, None),
        (32.961, 1.72, (1.5312, 56.51)),  # 15
        (-13.652, d16, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, 0.53, None),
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
