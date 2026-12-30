"""Scanner reading lens, 6 elements, 43 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.029247, -1.17034e-06, 2.88618e-10, -2.06262e-11, 1.4384e-15),
    7: (-0.015128, 6.1667e-06, -5.49297e-08, 1.30015e-09, -5.67732e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.36, 5.651, 1.81079),  # 1
    (157.986, 1.739, 1.76552),
    (40.478, 0.1, None),
    (16.379, 3.293, 1.83683),
    (10.905, 10.733, None),  # 5
    (-10.208, 2.352, 1.83683),
    (-14.045, 0.1, None),
    (-89.681, 1.0, 1.80774),
    (96.139, 4.999, 1.82891),
    (-20.317, 28.779, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.076605, None),  # 12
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
