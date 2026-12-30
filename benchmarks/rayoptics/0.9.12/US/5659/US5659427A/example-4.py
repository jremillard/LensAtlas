"""Camera finder eyepiece with adjustable focus, 4 elements, 67.097 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (3.603, 0.28),
    2: (2.866, 1.017),
    3: (0.69, 3.193),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -4.0706e-06, -1.5046e-08, -5.3401e-13),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (109.8589, 80.087, 1.5254),  # 1
        (0.0, 1.5, None),
        (-41.6869, 1.266, 1.72825),
        (76.7085, d4, None),
        (81.6048, 2.766, 1.713),  # 5
        (-71.5895, 0.434, None),
        (48.7911, 2.304, 1.713),
        (-161.8529, d8, None),
        (0.0, 0.848, 1.51633),
        (0.0, 18.0, None),  # 10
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
out["diopters_1"] = None  # this program cannot calculate it
out["diopters_2"] = None  # this program cannot calculate it
out["diopters_3"] = None  # this program cannot calculate it
print(json.dumps(out))
