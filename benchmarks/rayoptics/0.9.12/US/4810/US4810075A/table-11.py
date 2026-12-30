"""Wide projection television lens with a cooled tube, F/0.91, table 11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 819.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.701, -2.4577e-06, -6.9851e-10, -8.1041e-13, 4.3027e-16),
    2: (-100.0, -2.2519e-06, -7.6515e-10, 1.2566e-14, 1.5082e-16),
    5: (-50.0, 1.8588e-06, -1.2544e-10, -4.3664e-13, 4.1362e-16),
    6: (-3.639, 2.4502e-08, 2.8046e-10, -3.6344e-13, 2.8625e-16),
    7: (-0.09955, -6.5347e-06, 1.8582e-10, -1.7284e-12, 8.5182e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (87.637, 12.39, 1.4936),  # 1
    (435.438, 18.6481, None),
    (88.969, 9.0, 1.51827),
    (330.814, 2.5, None),
    (124.525, 14.5, 1.4936),  # 5
    (-101.82, 36.5, None),
    (-61.55, 1.97, 1.4936),
    (0.0, 3.0, 1.41),
    (0.0, 5.0, 1.5403),
    (0.0, 5.0, 1.41),  # 10
    (0.0, 12.5, 1.5403),  # 11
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
