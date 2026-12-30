"""Wide-angle lens, 3 elements, 1.27 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.063  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.52736, -0.0174531, 0.000896687, -2.07961e-05, 0.0, 0.0),
    2: (-1.15811, -0.0865889, 0.000923932, 0.00115769, 0.0, 0.0),
    3: (-1.0, -0.000375158, 0.00970823, 0.00233549, -0.000856603, 8.20186e-05),
    4: (7.59335, 0.529215, 0.900953, -2.53915, 39.3047, 0.0),
    6: (-54.8167, 1.07346, -4.03356, 25.1012, -65.7883, 0.0),
    7: (-1.22, 0.00252, 0.172, 0.678, 1.98, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.5071, 2.145, 1.535),  # 1
    (0.6937, 0.393, None),
    (1.6448, 1.952, 1.634),
    (1.42174, 0.425, None),
    (0.0, -0.031, None),  # 5
    (2.02401, 0.815, 1.544),
    (-0.7574, 0.5, None),
    (0.0, 0.7, 1.517),
    (0.0, 0.795, None),  # 9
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
