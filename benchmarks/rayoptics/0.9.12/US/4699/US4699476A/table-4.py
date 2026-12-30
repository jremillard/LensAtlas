"""Wide projection television lens with 4 lenses, 65.5 mm F/1.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 525.0  # nm
STOP = 2  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 684.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 9.862e-07, 3.505e-10, 1.398e-14),
    5: (0.0, -4.952e-07, -1.777e-12, -6.372e-14),
    7: (-0.2256, 0.0, -6.854e-10, 1.054e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (151.8, 3.0, 1.5727),  # 1
    (146.6, 22.23, None),
    (89.3, 26.66, 1.5727),
    (-129.3, 4.23, None),
    (509.5, 29.29, 1.5727),  # 5
    (-86.6, 41.38, None),
    (-38.2, 5.0, 1.5727),
    (0.0, 0.0, None),
    (0.0, 6.0, 1.52),  # 9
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
out["f_picture"] = None  # this program cannot calculate it
print(json.dumps(out))
