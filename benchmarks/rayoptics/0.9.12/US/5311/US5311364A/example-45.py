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
    1: (-0.018088, -8.4225e-07, 1.13202e-09, -9.25894e-12, -3.4644e-14),
    10: (-0.034427, 1.4312e-06, -4.64287e-09, 3.09905e-11, -3.5802e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.446, 6.824, 1.816),  # 1
    (133.444, 2.244, 1.81597),
    (38.06, 0.1, None),
    (14.797, 2.691, 1.847),
    (10.395, 10.663, None),  # 5
    (-9.235, 2.041, 1.847),
    (-12.17, 0.1, None),
    (-86.64, 1.945, 1.81639),
    (103.205, 5.181, 1.82512),
    (-20.118, 28.904, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 0.007089509, None),  # 12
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
