"""Zoom lens, 7 elements, 6.6 to 18.82 mm, f/1.96 to 3.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.33  # no value depends on it

POSITIONS = {  # d6, d12, d18
    1: (13.53, 8.19, 0.488708),
    2: (5.75, 12.3, 0.497134),
    3: (1.15, 19.23, 0.506208),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000908795, -5.66115e-05, 1.79363e-06, -2.64987e-08, 1.55558e-10),
    2: (0.0, 0.000705999, -5.62207e-05, -4.84236e-08, 6.52311e-08, -1.39692e-09),
    7: (0.0, -0.000329615, -8.69046e-07, -1.90336e-08, -3.22161e-09, 0.0),
    8: (0.0, 0.00036973, -9.71883e-07, -5.82142e-08, 0.0, 0.0),
    13: (0.0, -0.00792748, 0.000645709, -2.23222e-05, 6.79738e-08, 3.12782e-09),
    14: (0.0, -0.00980709, 0.000796636, -2.87699e-05, 2.84988e-07, 0.0),
}  # fmt: skip


def rows(d6, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (17.897, 0.76, 1.8061),  # 1
        (6.06, 3.11, None),
        (10.235, 1.79, 1.84666),
        (35.572, 1.47, None),
        (-11.491, 0.6, 1.713),  # 5
        (-975.094, d6, None),
        (7.081, 2.37, 1.63246),
        (-24.413, 0.76, None),
        (9.621, 0.6, 1.94595),
        (5.884, 2.57, None),  # 10
        (-48.524, 1.23, 1.51742),
        (-9.264, d12, None),
        (22.153, 0.8, 1.5247),
        (11.862, 0.56, None),
        (0.0, 0.64, 1.54892),  # 15
        (0.0, 0.64, None),
        (0.0, 0.64, 1.5168),
        (0.0, d18, None),  # 18
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
