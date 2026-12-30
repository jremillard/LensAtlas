"""Projection lens with small lateral color for a small panel, 13.4 mm, F/3, table 1D. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.6  # nm
STOP = 6
EPD = 0.67  # no value depends on it
DISTANCE = 990.661  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -4.1055e-08, 7.5201e-09, -7.4178e-11, 6.4778e-14, 1.4525e-16, -3.8985e-20),
    2: (-0.87623, 2.4287e-05, -3.8037e-08, 1.4486e-09, -8.1959e-12, -1.4643e-14, 1.3569e-16),
    13: (0.0, 1.4875e-05, 2.2348e-08, -1.4883e-10, 6.6828e-13, -1.44e-15, 1.9154e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (77.4529, 3.32, 1.5333),  # 1
    (11.2265, 17.524, None),
    (-100.0278, 1.66, 1.713),
    (46.2601, 5.395, 1.69894),
    (-37.3085, 15.90334, None),  # 5
    (0.0, 16.77422, None),
    (0.0, 7.885, 1.48749),
    (-17.4982, 1.66, 1.80518),
    (-46.0327, 0.415, None),
    (70.7374, 8.3, 1.58913),  # 10
    (-31.5287, 0.415, None),
    (-419.6868, 4.98, 1.49174),
    (-46.9933, 5.57933, None),
    (0.0, 30.0, 1.5168),
    (0.0, 2.75, 1.45846),  # 15
    (0.0, 5.02074, None),  # 16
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
print(json.dumps(out))
