"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.435, 248.34 nm, table 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.34  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 5.4824  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 5.90655e-12, 8.61447e-17, 5.86675e-22, 8.42714e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 34.0, 1.46791),  # 1
    (0.0, 0.0, None),
    (0.0, 28.3056, 1.46791),
    (-114.898, 4.4701, None),
    (-101.751, 77.8, 1.5084),  # 5
    (-145.446, 1.6688, None),
    (-647.352, 38.0, 1.46791),
    (-447.517, 1.5, None),
    (-1817.472, 38.0, 1.5084),
    (-5113.783, 310.7731, None),  # 10
    (-531.928, -310.7731, "mirror"),
    (-5113.783, -38.0, 1.5084),
    (-1817.472, -1.5, None),
    (-447.517, -38.0, 1.46791),
    (-647.352, -1.6688, None),  # 15
    (-145.446, -77.8, 1.5084),
    (-101.751, -4.4701, None),
    (-114.898, -28.3056, 1.46791),
    (0.0, 0.0, None),
    (0.0, -34.0, 1.46791),  # 20
    (0.0, -5.4824, None),  # 21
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
