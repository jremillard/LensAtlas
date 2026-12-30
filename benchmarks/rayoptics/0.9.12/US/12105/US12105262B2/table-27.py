"""Camera lens, 5 elements, 16.6941 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.021, -0.0007937, -1.022e-05, -5.59e-07, 2.308e-08, -3.466e-10),
    2: (-0.173, -0.001073, -1.928e-05, -1.09e-06, 6.519e-08, -1.342e-09),
    9: (92.0, -0.0009882, -6.257e-06, 3.487e-09, -1.567e-08, 1.397e-09),
    10: (63.0, -0.001186, 3.027e-05, -2.05e-06, 1.102e-07, -1.704e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.3994, 1.9162, 1.59),  # 1
    (5.774, 1.3327, None),
    (0.0, 3.0594, None),
    (-45.7071, 4.7544, 1.62),
    (-11.1557, 0.1, None),  # 5
    (8.846, 3.9974, 1.62),
    (-34.7818, 4.3431, 1.73),
    (9.7807, 2.8527, None),
    (-53.6871, 3.5863, 1.65),
    (-131.2685, 0.9689, None),  # 10
    (0.0, 1.05, 1.52),
    (0.0, 1.9052, None),  # 12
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
