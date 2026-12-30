"""Projection television lens, 9 lenses, f = 224.86 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (5.0, 2.3291e-08, 2.87592e-12, 4.42108e-16, -3.39607e-20),
    4: (5.0, 7.12284e-08, 3.05053e-12, 7.53804e-16, -4.48638e-20),
    15: (0.270342, -2.6463e-07, -1.44235e-11, 4.06866e-16, -1.55276e-19),
    16: (1.821094, -2.3629e-07, -1.55106e-11, 7.18309e-16, -8.22644e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (189.286, 30.846431, 1.59149),  # 1
    (584.552, 2.205591, None),
    (403.26545, 13.470827, 1.49195),
    (608.9192, 28.939889, None),
    (-904.76, 7.36588, 1.62421),  # 5
    (194.92, 35.298798, None),
    (270.6, 32.587343, 1.59149),
    (-633.716, 3.034538, None),
    (236.17, 34.875504, 1.59149),
    (-593.88, 8.226973, None),  # 10
    (-568.84, 14.064038, 1.62421),
    (260.44, 6.771413, None),
    (412.434, 35.0, 1.59149),
    (-282.19, 77.387553, None),
    (-531.30067, 16.337333, 1.48937),  # 15
    (-537.19598, 35.56828, None),
    (-126.718, 6.388897, 1.62421),
    (0.0, 15.0, 1.40186),
    (0.0, 11.0, 1.53968),
    (0.0, 0.0, None),  # 20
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
