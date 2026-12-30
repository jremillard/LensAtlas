"""Infrared projection lens, 2 elements, 3.34 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.65438, 0.061668, 0.59039, -2.4289, 7.7639, -11.812, 7.5943),
    4: (4.1653, -0.021286, 1.08, -6.3584, 28.667, -62.459, 56.756),
    5: (-1.2968, -1.1934, 2.5743, -73.91, 560.14, -1751.0, 39.483),
    6: (0.10929, 0.065364, 0.20855, -1.1699, 8.6673, -21.232, 18.67),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.02, None),  # 1
    (0.0, 0.02, None),
    (0.926, 0.584, 1.6112),
    (1.701, 1.2, None),
    (-0.819, 1.098, 1.6112),  # 5
    (-0.84, 0.65, None),  # 6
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
