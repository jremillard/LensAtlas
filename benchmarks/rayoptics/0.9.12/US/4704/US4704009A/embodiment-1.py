"""Projection television lens, 98.082 mm F/1.2, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.0  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-105.082, 7.63139e-08, 1.51074e-11, -5.37271e-15, 1.40373e-19),
    2: (-0.0438641, 1.98038e-07, 4.97534e-11, -1.0539e-14, 5.96385e-19),
    3: (-0.194627, -8.07044e-08, 2.13916e-11, -1.53137e-14, 4.36742e-18),
    4: (-1014.49, 5.85368e-07, 6.58807e-12, 7.00464e-15, 2.12344e-18),
    7: (-0.247037, -5.51369e-06, 3.74904e-09, -2.06537e-12, 1.23146e-16),
    8: (-153904.0, -9.85118e-07, 8.87484e-10, -3.41061e-13, 4.76382e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1280.017, 8.74, 1.49383),  # 1
    (788.351, 111.906, None),
    (63.65, 21.54, 1.49383),
    (1059.977, 9.1, None),
    (352.492, 12.72, 1.59143),  # 5
    (-174.508, 59.39, None),
    (-55.751, 5.89, 1.49383),
    (-1396.607, 17.7, None),
    (0.0, 11.3, 1.50701),  # 9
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
