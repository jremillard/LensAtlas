"""Projection television lens, 5 lenses, F/1, f = 86.82 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 799.84  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.006, -2.541e-07, 9.411e-11, 3.956e-14, -2.312e-17),
    2: (0.0, 3.418e-07, 2.565e-10, -4.913e-14, 1.77e-17),
    3: (0.0, -1.544e-07, -1.516e-10, 1.466e-13, -1.914e-17),
    4: (0.0, -7.016e-07, -2.286e-10, 2.178e-13, -5.138e-17),
    7: (0.0, -7.349e-07, -7.703e-10, -4.248e-13, -2.056e-16),
    8: (0.0, -8.473e-08, -7.757e-10, -5.346e-13, -2.545e-17),
    9: (-1.0, -1.237e-06, -3.571e-10, 8.185e-14, -2.29e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (87.836, 7.605, 1.492),  # 1
    (259.243, 6.97, None),
    (156.037, 3.0, 1.492),
    (98.599, 25.734, None),
    (70.794, 22.437, 1.519),  # 5
    (-236.639, 22.581, None),
    (285.489, 7.887, 1.492),
    (-283.923, 37.0, None),
    (-33.764, 4.0, 1.491),
    (-47.0, 5.0, 1.438),  # 10
    (0.0, 10.3, 1.542),
    (0.0, 0.0, None),  # 12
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
