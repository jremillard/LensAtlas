"""Projection television lens, 106.287 mm F/1.15, embodiment 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.0  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-76496.5, 2.85526e-08, 7.30268e-12, -1.18634e-15, 3.15567e-20),
    2: (99.9223, 7.95969e-08, 3.56754e-11, -7.05636e-15, 7.57821e-19),
    3: (-0.151018, -5.85677e-08, 1.78349e-11, -1.42113e-14, 2.87506e-18),
    4: (-1014.5, 5.14373e-07, 5.0868e-12, -2.10352e-15, 2.43371e-18),
    7: (0.172768, -3.46249e-06, 2.11443e-09, -1.03361e-12, 9.83104e-17),
    8: (0.0, -1.11968e-06, 8.40665e-10, -2.75243e-13, 3.50564e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5140.17, 7.0, 1.49383),  # 1
    (858.704, 120.0, None),
    (69.308, 24.22, 1.49383),
    (961.584, 8.77, None),
    (355.946, 15.4, 1.59143),  # 5
    (-187.109, 62.81, None),
    (-60.0, 4.0, 1.49383),
    (4498.121, 18.6, None),
    (0.0, 11.3, 1.50701),  # 9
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
print(json.dumps(out))
