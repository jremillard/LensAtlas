"""Projection television lens with a thin correction lens, 6 lenses, f = 168 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.401e-07, -2.852e-11, -8.694e-16, -1.983e-19, 4.7e-23, -3.071e-27),
    2: (0.0, -1.956e-07, -2.302e-11, 1.56e-15, -6.804e-19, 1.246e-22, -8.422e-27),
    9: (0.0, 2.561e-07, -4.838e-11, 4.407e-16, 2.616e-18, 1.979e-21, -5.595e-25),
    10: (0.0, 4.413e-07, -1.366e-10, 1.1e-13, -6.114e-17, 2.027e-20, -2.456e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (258.727, 21.7, 1.491),  # 1
    (-1207.846, 47.75, None),
    (-329.768, 7.4, 1.673),
    (137.72, 0.74, None),
    (142.596, 30.0, 1.589),  # 5
    (-277.752, 0.25, None),
    (133.119, 32.4, 1.517),
    (-253.948, 57.49, None),
    (396.343, 10.0, 1.491),
    (479.403, 31.4, None),  # 10
    (-69.734, 4.76, 1.491),
    (0.0, 16.27048, None),  # 12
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
