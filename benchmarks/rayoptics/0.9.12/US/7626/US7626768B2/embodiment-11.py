"""Zoom lens, 8 elements, 6.71 to 19.11 mm, f/1.96 to 3.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.34  # no value depends on it

POSITIONS = {  # d6, d14, d20
    1: (14.0, 7.23, 0.49167),
    2: (5.92, 11.54, 0.494313),
    3: (1.15, 18.8, 0.492262),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000765552, -3.73883e-05, 1.05806e-06, -1.44013e-08, 8.24195e-11),
    2: (0.0, 0.000640643, -4.06795e-05, 3.142e-07, 1.86716e-08, -4.30497e-10),
    9: (0.0, -9.82365e-05, -1.65981e-06, 1.11062e-07, -8.98355e-09, 0.0),
    10: (0.0, 0.000650969, 7.92004e-06, -6.07931e-07, 1.03289e-08, 0.0),
}  # fmt: skip


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (19.622, 0.72, 1.80139),  # 1
        (6.259, 2.66, None),
        (9.86, 1.5, 1.92286),
        (16.423, 2.52, None),
        (-9.063, 0.6, 1.72916),  # 5
        (-18.779, d6, None),
        (8.982, 2.15, 1.497),
        (-100.0, 0.1, None),
        (6.397, 2.84, 1.497),
        (26.611, 1.07, None),  # 10
        (16.986, 0.46, 2.1312),
        (5.793, 1.78, None),
        (10.614, 1.8, 1.5927),
        (-16.34, d14, None),
        (-9.688, 0.6, 1.7725),  # 15
        (-13.28, 0.5, None),
        (0.0, 0.64, 1.54892),
        (0.0, 0.64, None),
        (0.0, 0.64, 1.5168),
        (0.0, d20, None),  # 20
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
