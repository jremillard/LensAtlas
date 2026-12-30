"""Video lens, 9 elements, 5.961 to 35.796 mm, f/1.44 to 1.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d12, d15, d17
    1: (1.0, 15.894, 6.526, 2.019, 0.8770849),
    2: (10.55, 6.344, 4.324, 4.222, 0.8710143),
    3: (13.871, 3.023, 5.874, 2.671, 0.8591423),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1.293, -7.135e-05, -9.31e-08, -1.395e-08, 2.803e-10),
    15: (2.278, 8.665e-05, -7.322e-07, -1.07e-08, -9.903e-11),
}  # fmt: skip


def rows(d5, d10, d12, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (40.151, 0.9, 1.80518),  # 1
        (19.849, 4.8, 1.58913),
        (-76.574, 0.2, None),
        (14.954, 2.2, 1.58913),
        (27.879, d5, None),  # 5
        (17.496, 0.7, 1.58913),
        (5.468, 3.2, None),
        (-8.045, 0.7, 1.66672),
        (6.929, 2.4, 1.80518),
        (97.444, d10, None),  # 10
        (18.528, 2.6, 1.59561),
        (-25.947, d12, None),
        (16.225, 0.7, 1.84666),
        (6.821, 4.2, 1.6779),
        (-20.544, d15, None),  # 15
        (0.0, 8.0, None),
        (0.0, d17, None),  # 17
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
