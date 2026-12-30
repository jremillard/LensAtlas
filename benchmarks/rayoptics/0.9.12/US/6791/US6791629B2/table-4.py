"""US6791629B2: projection television lens, 66.686 mm, F/1.25, table 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d12
    1: (555.75, 23.315, -0.00048092),
    2: (595.56, 22.965, -0.00057864),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.6519e-06, -2.2063e-09, -1.5806e-12, 2.3455e-15, -8.3472e-19, 7.4111e-23),
    2: (0.0, -2.8153e-07, -3.0635e-09, 3.062e-13, 1.0863e-15, -2.78e-19, 1.3038e-23),
    7: (0.0, -3.7496e-06, 5.0056e-10, -6.186e-12, 3.8274e-15, -2.3407e-18, 2.4054e-21),
    8: (0.0, -5.189e-07, -3.7034e-09, 3.8532e-12, -6.4432e-15, 5.6659e-18, -1.2687e-21),
    9: (0.0, -1.807e-06, 1.3298e-08, -2.7646e-11, 3.8134e-14, -2.7761e-17, 9.0371e-21),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (48.2818, 5.0, 1.49378),  # 1
        (50.6927, 17.81595, None),
        (0.0, 7.5, None),
        (54.153, 19.0, 1.59143),
        (-184.8429, 9.65566, None),  # 5
        (0.0, 6.2, None),
        (-1368.4931, 8.0, 1.49378),
        (-74.3722, d8, None),
        (-32.2393, 4.0, 1.49378),
        (-38.0, 8.0, 1.42602),  # 10
        (0.0, 14.1, 1.56),
        (-350.0, d12, None),  # 12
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
