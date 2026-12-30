"""Projector zoom lens for a tilting-mirror chip, 21 to 30 mm, F/3, 11 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14
    1: (42.0116, 10.033),
    2: (15.0114, 33.5026),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.639507, -3.53761e-06, -7.96997e-10, -4.74801e-14, 5.54876e-17),
    8: (0.0, -2.64781e-06, -2.77483e-10, -1.85822e-13, 0.0),
}  # fmt: skip


def rows(d7, d14):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (516.185912, 2.9972, 1.5168),  # 1
        (40.333422, 8.89, None),
        (70.512178, 5.0038, 1.4918),
        (41.778428, 10.6934, None),
        (2622.288126, 2.9972, 1.56883),  # 5
        (36.933124, 9.4488, 1.7552),
        (60.684918, d7, None),
        (102.147624, 10.1854, 1.4918),
        (-90.149172, 35.8648, None),
        (-142.05331, 3.9878, 1.7552),  # 10
        (97.80905, 13.589, 1.5168),
        (-65.181226, 2.3368, None),
        (86.388448, 10.8966, 1.62041),
        (-122.901456, d14, None),
        (21.740622, 5.0038, 1.7552),  # 15
        (18.036032, 4.0132, None),
        (0.0, 2.0066, None),
        (328.254106, 7.0104, 1.56883),
        (-21.408644, 2.9972, 1.7552),
        (-46.084236, 30.988, None),  # 20
        (0.0, 2.9972, 1.487),
        (0.0, 0.9906, None),  # 22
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
out["length_1"] = None  # this program cannot calculate it
out["length_2"] = None  # this program cannot calculate it
print(json.dumps(out))
