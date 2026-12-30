"""Projection television lens, 7 lenses, F/1.2, f = 136.18 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1249.9  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.331488, 8.39622e-08, 5.93244e-11, 3.13441e-15, 3.91019e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (182.866, 15.0, 1.72391),  # 1
    (-4414.347, 0.41, None),
    (96.423, 15.28, 1.69661),
    (289.896, 7.01, None),
    (-3000.0, 4.38, 1.73429),  # 5
    (79.552, 66.5, None),
    (117.37, 25.44, 1.60548),
    (-155.853, 1.06, None),
    (-166.538, 3.68, 1.62409),
    (-347.184, 25.92, None),  # 10
    (172.816, 29.58, 1.51825),
    (-521.651, 29.44, None),
    (-59.855, 5.32, 1.58975),
    (0.0, 8.41, None),
    (0.0, 16.13, 1.54212),  # 15
    (0.0, 0.0, None),  # 16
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
