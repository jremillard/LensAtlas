"""Wide projection television lens with a cooled tube, F/0.91, table 5. RayOptics 0.9.12.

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
    1: (-1.9294, -1.0254e-06, -3.8279e-10, -6.1606e-13, 1.3589e-16),
    2: (-16710.2, -8.47e-07, -7.2228e-10, -2.0155e-14, 1.674e-17),
    3: (0.6876, -8.2913e-07, 2.1159e-09, -1.8364e-12, 7.3846e-16),
    4: (-7.887, -3.8067e-07, 1.2746e-10, -5.84e-14, 1.6748e-16),
    5: (-0.1521, -4.8868e-06, -2.875e-09, 2.3051e-12, -1.6748e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (70.8929, 14.764, 1.4936),  # 1
    (1344.7, 25.089, None),
    (73.128, 22.5, 1.4936),
    (-95.217, 29.876, None),
    (-52.509, 1.97, 1.4936),  # 5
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
