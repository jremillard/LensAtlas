"""Zoom lens, 14 elements, 17.55 to 52.7 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.88  # no value depends on it

POSITIONS = {  # d5, d12, d18, d25
    1: (42.3175, 1.35, 19.8298, 38.59993),
    2: (14.6473, 13.2558, 14.0455, 42.74867),
    3: (1.75, 26.8816, 5.7725, 51.92616),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 4.4061e-06, -5.8929e-11, 1.1253e-11, -1.8542e-14, 1.3297e-17),
    6: (0.0, -1.929e-06, 2.7118e-10, 2.5089e-12, 0.0, 0.0),
    11: (0.0, 1.5661e-06, -1.5382e-10, -4.1712e-13, -6.2541e-16, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (68.8329, 2.5, 1.744429),  # 1
        (23.7109, 22.4287, None),
        (-58.4517, 1.3, 1.518601),
        (70.0469, 2.9936, 1.80518),
        (243.9094, d5, None),  # 5
        (140.0441, 3.4072, 1.6779),
        (-118.9794, 0.1, None),
        (124.693, 1.0, 1.84666),
        (34.203, 5.1696, 1.618),
        (-189.4107, 4.8624, None),  # 10
        (53.9597, 5.3, 1.739929),
        (-211.88, d12, None),
        (0.0, 1.2, None),
        (172.5088, 4.0, 1.84666),
        (-28.2347, 1.0, 1.804),  # 15
        (89.6343, 1.9, None),
        (-39.5906, 1.0, 1.804),
        (99.5109, d18, None),
        (-134.6632, 2.9801, 1.49782),
        (-28.2015, 0.1, None),  # 20
        (217.9857, 4.0048, 1.618),
        (-73.2014, 0.1, None),
        (52.8039, 5.0164, 1.49782),
        (-32.8433, 1.0, 1.84666),
        (-316.9872, d25, None),  # 25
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
