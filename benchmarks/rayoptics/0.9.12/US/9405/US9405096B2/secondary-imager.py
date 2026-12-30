"""Small auxiliary camera lens with three elements, 0.75 mm F/3.3, secondary imager. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 600.0  # nm
STOP = 2
EPD = 0.038  # no value depends on it
DISTANCE = 500.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -8.2149538, 357.50983, -16774.664, 368592.59, -3038141.5),
    4: (0.0, -20.095362, 292.3116, -2265.8684, 9377.0861, -13967.822),
    5: (0.0, -15.043092, 155.53925, -493.80101, 610.8048, 0.0),
    6: (0.0, 2.4006246, -33.994105, 119.61178, -133.14971, 0.0),
    7: (0.0, 1.0814679, -8.958408, 25.738143, -43.208755, 16.62109),
    8: (0.0, 0.64830739, 24.821305, -102.1503, 156.58618, -85.760241),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1, None),  # 1
    (0.0, 0.09, None),
    (3.886472, 0.509, 1.534418),
    (-0.5782696, 0.06487581, None),
    (-0.5383768, 0.303, 1.636259),  # 5
    (-1.698374, 0.05130877, None),
    (0.713348, 0.565, 1.534418),
    (-0.7618981, 0.04783424, None),
    (0.0, 0.3, 1.516296),
    (0.0, 0.15, None),  # 10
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
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
