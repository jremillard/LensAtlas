"""Camera lens, 6 elements, 6.02 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    9: (0.0, -0.000369067, -6.12964e-05, 1.26636e-05, -1.44535e-06, 8.06838e-08, -1.75019e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-8.673, 0.75, 1.51633),  # 1
    (6.551, 0.6, None),
    (8.016, 1.6, 1.95906),
    (44.256, 0.5, None),
    (0.0, 0.8, None),  # 5
    (-6.111, 1.0, 1.84666),
    (6.966, 3.46, 1.7725),
    (-6.966, 0.15, None),
    (7.045, 2.98, 1.59201),
    (-9.753, 0.8, 1.6398),  # 10
    (-16.577, 7.43, None),
    (0.0, 0.7, 1.51633),
    (0.0, 0.499965, None),  # 13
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
