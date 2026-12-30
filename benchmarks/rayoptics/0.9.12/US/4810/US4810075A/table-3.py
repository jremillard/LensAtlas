"""Wide projection television lens with a cooled tube, F/0.91, table 3. RayOptics 0.9.12.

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
    1: (-2.14273, -1.0977e-06, -4.2791e-10, -6.2481e-13, 1.3913e-16),
    2: (-2231.044, -8.9896e-07, -7.5804e-10, -2.8993e-14, 1.7578e-17),
    3: (0.5655, -9.2461e-07, 2.1186e-09, -1.8462e-12, 7.0346e-16),
    4: (-8.4915, -4.016e-07, 6.2255e-11, -9.5483e-14, 1.7222e-16),
    5: (-0.19658, -4.7511e-06, -3.0027e-09, 2.268e-12, -1.3932e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (72.0293, 13.764, 1.4936),  # 1
    (787.6048, 25.7404, None),
    (71.6792, 22.5, 1.4936),
    (-94.2325, 31.38, None),
    (-52.9143, 1.97, 1.4936),  # 5
    (0.0, 3.0, 1.41),
    (0.0, 5.0, 1.5403),
    (0.0, 5.0, 1.41),
    (0.0, 12.5, 1.5403),  # 9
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
