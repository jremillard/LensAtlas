"""Projection lens, 6 elements, 17.07 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.85  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.01201, 6.774e-05, -4.524e-06, 2.294e-07, -3.23e-09),
    2: (-0.000645, 0.0001098, 6.549e-05, 2.996e-06, -7.275e-09),
    6: (-2.916, -0.001426, 4.43e-05, 3.259e-06, 5.272e-09),
    7: (-0.08798, 0.0002561, 3.505e-06, 5.538e-07, 1.652e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.05, 6.571, 1.63191),  # 1
    (4.107, 1.6, None),
    (27.608, 2.76, 1.713),
    (-3.916, 0.5, 1.6398),
    (0.0, 1.37, None),  # 5
    (-5.82, 2.97, 1.49176),
    (-7.27, 0.36, None),
    (-48.56, 3.4, 1.618),
    (-8.547, 0.5, None),
    (0.0, 0.7, 1.51007),  # 10
    (0.0, 12.15, None),
    (15.478, 2.0, 1.84666),
    (26.07, 1.5, None),
    (0.0, 0.62, 1.51007),
    (0.0, 0.0, None),  # 15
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
