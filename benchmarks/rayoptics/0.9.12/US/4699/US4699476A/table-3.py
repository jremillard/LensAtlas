"""Wide projection television lens with 4 lenses, 78.4 mm F/1.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 525.0  # nm
STOP = 2  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 800.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 6.416e-07, -1.043e-11, 1.096e-13, -1.379e-17),
    5: (0.0, -1.086e-06, 1.292e-10, -1.605e-13, 2.513e-17),
    7: (-0.2597, 0.0, 1.022e-09, -4.085e-13, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (98.1, 5.0, 1.5727),  # 1
    (131.7, 29.88, None),
    (83.7, 25.0, 1.5727),
    (-141.3, 24.64, None),
    (-400.4, 15.0, 1.5727),  # 5
    (-91.4, 30.81, None),
    (-42.5, 5.0, 1.5727),
    (0.0, 3.0, 1.41),
    (0.0, 8.0, 1.52),  # 9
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
