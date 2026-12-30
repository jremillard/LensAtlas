"""Projection television lens corrected for color, with 6 lenses, f = 121.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 1.3e-07, -1.22e-12, 8.4e-16, 6.5e-21),
    4: (0.0, 1.32e-07, 1.42e-11, -2.81e-15, 3.09e-19),
    9: (0.0, -9.74e-08, -5.36e-11, 5.29e-15, -1.49e-18),
    11: (0.0, -1.07e-06, 5.34e-10, -2.06e-13, 3.88e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-419.416, 8.0, 1.491),  # 1
    (-430.17, 87.073, None),
    (105.693, 22.054, 1.491),
    (-950.183, 0.2, None),
    (358.305, 5.644, 1.717),  # 5
    (111.913, 0.25, None),
    (80.145, 34.847, 1.517),
    (-222.07, 0.258, None),
    (889.003, 6.0, 1.491),
    (0.0, 65.321, None),  # 10
    (-52.251, 2.352, 1.491),
    (0.0, 11.88815, None),  # 12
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
