"""Camera lens, 10 elements, 28.46 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d19
    1: (2.391, 1.972, 36.918934),
    2: (0.547, 0.548, 42.161455),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 2.7828e-05, 4.2208e-08, -6.7992e-11, -2.3513e-13),
}  # fmt: skip


def rows(d4, d11, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (53.6658, 2.2881, 1.816),  # 1
        (22.8214, 8.2817, None),
        (127.6934, 3.7946, 1.80518),
        (-202.067, d4, None),
        (98.0057, 1.7934, 1.60311),  # 5
        (26.4413, 6.8366, None),
        (-52.3455, 1.7939, 1.59551),
        (126.9261, 0.15, None),
        (35.2768, 7.0918, 1.83481),
        (-28.8419, 1.7931, 1.7552),  # 10
        (-69.9, d11, None),
        (25.8777, 2.9897, 1.7725),
        (37.6353, 6.6994, None),
        (0.0, 6.2338, None),
        (-18.4109, 1.7953, 1.7552),  # 15
        (72.7063, 3.6366, 1.6779),
        (-42.7657, 0.9774, None),
        (-850.7289, 5.8926, 1.7725),
        (-22.0879, d19, None),  # 19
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
print(json.dumps(out))
