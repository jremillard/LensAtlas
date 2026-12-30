"""Camera lens, 5 elements, 24.3 mm, f/3.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-0.10246, 0.00070434, 2.0842e-05, -3.6425e-10, 1.6022e-08, -7.4142e-13),
    9: (1.4876, -8.4444e-06, -5.0966e-06, 8.1658e-08, -2.7333e-09, 5.944e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-32.334, 1.0, 1.75),  # 1
    (33.696, 1.5, None),
    (7.872, 3.2, 1.8042),
    (99.501, 0.8, None),
    (38.123, 1.2, 1.7552),  # 5
    (15.792, 1.0, None),
    (0.0, 2.5, None),
    (95.042, 2.7, 1.5834),
    (-12.5, 4.2, None),
    (-7.246, 1.8, 1.75),  # 10
    (-23.669, 8.774315, None),  # 11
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
