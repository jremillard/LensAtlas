"""Small lens for an image sensor, 2 elements, 6.01 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.3  # no value depends on it
DISTANCE = 308.434  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.784881, 0.00164109, 3.4221e-05, 0.0, 0.0),
    2: (-1.26037, -0.0149559, 0.0024646, 0.0, 0.0),
    3: (-0.966747, -0.0656687, 0.013579, -0.000486677, -0.000301009),
    4: (-7.8352, 0.000466273, -0.00800952, 0.00218457, -0.000192248),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.412, 5.94, 1.55),  # 1
    (14.137, 0.5, None),
    (2.903, 1.0, 1.55),
    (2.527, 0.5, None),
    (0.0, 0.7, 1.51633),  # 5
    (0.0, 0.2219, None),  # 6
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
