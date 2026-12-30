"""Wide projection television lens with a cooled tube, F/0.91, table 2. RayOptics 0.9.12.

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
    1: (-1.9171, -1.02e-06, -3.7916e-10, -6.1651e-13, 1.3506e-16),
    2: (-53575.5, -8.451e-07, -7.185e-10, -1.956e-14, 1.6043e-17),
    3: (0.6733, -8.302e-07, 2.103e-09, -1.8471e-12, 7.3673e-16),
    4: (-7.4915, -3.9955e-07, 1.2045e-10, -6.7691e-14, 1.4311e-16),
    5: (-0.08958, -4.92989e-06, -3.11e-09, 2.2378e-12, -1.4784e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (71.2596, 14.968, 1.4936),  # 1
    (1764.882, 25.837, None),
    (74.14, 20.5, 1.4936),
    (-96.279, 30.65, None),
    (-54.432, 1.97, 1.4936),  # 5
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
