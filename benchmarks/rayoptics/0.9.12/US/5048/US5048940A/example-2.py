"""Projection television lens with liquid cooling, 136.05 mm F/1.2, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -4.16705e-07, -7.36454e-11, -1.21618e-14, -9.43824e-18),
    12: (0.0, 3.70354e-09, 1.22335e-11, 1.46884e-15, 2.3427e-18),
    13: (-0.542527, 5.33484e-09, 1.11594e-11, 6.57146e-14, -1.46494e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (193.583, 13.0, 1.72391),  # 1
    (10295.77, 1.0, None),
    (82.482, 15.3, 1.69661),
    (196.607, 7.0, None),
    (1438.919, 4.4, 1.73429),  # 5
    (74.611, 53.0, None),
    (96.269, 27.0, 1.60549),
    (-178.347, 8.3, None),
    (-161.709, 3.5, 1.58975),
    (-424.825, 34.95, None),  # 10
    (421.195, 5.0, 1.4941),
    (-342.616, 33.12, None),
    (-74.799, 3.5, 1.58975),
    (0.0, 16.0, 1.41),
    (0.0, 7.0, 1.54212),  # 15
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
