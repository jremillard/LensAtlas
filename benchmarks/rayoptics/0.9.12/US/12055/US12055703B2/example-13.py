"""Eyepiece for an electronic viewfinder, 5 elements, 17.45 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.87  # no value depends on it

POSITIONS = {  # d3, d11
    1: (2.022, 1.905),
    2: (2.334, 1.595),
    3: (2.93, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.08884, 8.42e-05, -8.15e-07, 5.98e-09, -2.31e-11),
    6: (-0.903298, 0.000176342, -6.18e-07, -1.99e-11, 1.23e-11),
    9: (-1.06676, 9.97e-05, -1.37e-07, -1.31e-09, 9.42e-12),
    11: (0.0, -0.000125046, 7.77e-07, -2.66e-09, 0.0),
    12: (0.0, -4.76149e-06, 3.10404e-07, -8.18407e-10, 0.0),
    13: (0.0, 0.0, 1.81911e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d11):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.2, 1.521),  # 1
        (0.0, 4.0, None),
        (0.0, d3, None),
        (38.776, 6.3687, 1.816),
        (-12.5871, 3.5857, None),  # 5
        (-6.6567, 1.9, 1.8081),
        (-32.3748, 0.3, None),
        (-57.5405, 4.834, 1.816),
        (-10.639, 0.3, None),
        (-25.5308, 2.9964, 1.51633),  # 10
        (-23.8389, d11, None),
        (96.2992, 1.5, 1.49171),
        (648.2457, 23.0, None),
        (0.0, 0.0, None),  # 14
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["dioptre_1"] = None  # this program cannot calculate it
out["dioptre_2"] = None  # this program cannot calculate it
out["dioptre_3"] = None  # this program cannot calculate it
print(json.dumps(out))
