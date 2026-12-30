"""Camera lens, 5 elements, 1 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.9583, 4.2589, -0.013839, 29.167, -49.631),
    4: (-1.7064, 2.6072, 0.14847, -140.01, 74.866),
    8: (-4.8076, 0.98739, -14.064, -11.646, 16.638),
    9: (-4.023, 2.6965, -21.772, 19.202, 79.036),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3172, 0.347, 1.92286),  # 1
    (1.3758, 0.3019, None),
    (-0.5444, 0.2384, 1.50848),
    (-0.5631, 0.2293, None),
    (0.0, 0.2293, None),  # 5
    (-1.9866, 0.5191, 1.6516),
    (-0.535, 0.0306, None),
    (1.0153, 0.1834, 1.50848),
    (0.8369, 0.5564, None),
    (0.0, 0.1987, 1.5168),  # 10
    (-4.5861, 0.000968, None),  # 11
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
