"""Disc reading optics, 2 lenses, NA 0.55, for a substrate of 0.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 635.0  # nm
STOP = 4
EPD = 0.12  # no value depends on it
DISTANCE = 0.55  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.03174, 0.00082371, 0.00021896, -4.7237e-06, 1.184e-05, -2.131e-06),
    5: (-1.7574, 0.018932, -0.0012233, 0.00018861, -9.3147e-06, 0.0),
    6: (-9.20981, 0.0061162, -0.00015274, -0.00014276, 1.7874e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 3.0, 1.514546),  # 1
    (0.0, 16.2, None),
    (-2.9942, 1.3, 1.4981),
    (-3.0208, 1.5, None),
    (1.9095, 2.7, 1.4981),  # 5
    (-2.9131, 1.162, None),
    (0.0, 0.8, 1.58),  # 7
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
