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
    3: (0.041769, 1.43347e-07, 1.00566e-09, 2.56045e-11, 3.04923e-13),
    4: (-0.005284, -7.20731e-07, 3.30973e-09, 1.14995e-10, 2.56502e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.063, 7.098, 1.816),  # 1
    (115.497, 2.223, 1.84316),
    (34.754, 0.475, None),
    (13.579, 2.336, 1.847),
    (10.023, 10.311, None),  # 5
    (-8.488, 1.878, 1.83824),
    (-10.765, 0.438, None),
    (-86.003, 2.182, 1.84068),
    (131.107, 5.532, 1.8169),
    (-20.536, 27.045, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.172088, None),  # 12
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
