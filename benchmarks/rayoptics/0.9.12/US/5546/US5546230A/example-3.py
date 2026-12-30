"""Zoom lens, 9 elements, 1 to 7.28 mm, f/2.05 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d12, d15, d19
    1: (0.06, 2.22, 0.86, 0.43, 0.2049229),
    2: (1.3, 0.99, 0.43, 0.86, 0.2037573),
    3: (2.03, 0.26, 0.74, 0.55, 0.2052566),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000232, 0.000191, -8.348e-05, -0.0001024),
    4: (9.802, 0.00489, -0.001166, -0.0007334, -0.0002577),
    11: (-0.8659, -0.01251, 0.001645, -0.004915, 0.007257),
    15: (-1.202, 0.05381, 0.04003, -0.09558, 0.04656),
    17: (18.18, -0.01533, 0.3898, -1.103, 1.131),
}  # fmt: skip


def rows(d4, d9, d12, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (2.296, 0.119, 1.84666),  # 1
        (1.708, 0.087, None),
        (1.844, 1.043, 1.618),
        (-12.37, d4, None),
        (23.226, 0.108, 1.883),  # 5
        (0.785, 0.376, None),
        (-1.707, 0.108, 1.51742),
        (1.038, 0.293, 1.84666),
        (7.705, d9, None),
        (0.0, 0.19, None),  # 10
        (1.4, 0.5, 1.58913),
        (-33.436, d12, None),
        (2.024, 0.108, 1.84666),
        (0.958, 0.565, 1.58913),
        (-3.091, d15, None),  # 15
        (-2.208, 0.108, 1.8061),
        (-5.576, 0.5, None),
        (0.0, 0.869, 1.51633),
        (0.0, d19, None),  # 19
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
