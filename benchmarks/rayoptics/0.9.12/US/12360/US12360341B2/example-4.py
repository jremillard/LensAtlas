"""Camera lens, 7 elements, 28 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.52197e-05, -7.06205e-07, 1.01999e-08, -2.76954e-10),
    13: (0.0, 9.97548e-05, -2.74503e-07, 4.0528e-08, -4.4012e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.447, 2.95, 1.854),  # 1
    (30.602, 0.7, 1.74077),
    (7.393, 2.11, None),
    (-18.01, 0.7, 1.60342),
    (56.812, 0.1, None),  # 5
    (18.661, 2.01, 1.83481),
    (-35.218, 1.22, None),
    (0.0, 1.2, None),
    (34.107, 2.7, 1.6516),
    (-7.705, 0.6, 1.51823),  # 10
    (59.118, 1.19, None),
    (-14.554, 1.0, 1.9027),
    (-19.65, 15.508, None),
    (0.0, 1.4, 1.51633),
    (0.0, 0.699924, None),  # 15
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
