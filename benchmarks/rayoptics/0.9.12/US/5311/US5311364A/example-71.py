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
    6: (0.00037, -8.3737e-06, 1.36348e-08, -1.38903e-09, 5.6338e-11),
    7: (-0.00319, 2.201e-06, -1.86949e-08, 5.73854e-10, 4.0414e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.873, 6.167, 1.72916),  # 1
    (116.599, 2.319, 1.78472),
    (40.833, 0.1, None),
    (13.298, 2.918, 1.84666),
    (9.763, 10.192, None),  # 5
    (-9.403, 2.768, 1.74077),
    (-12.964, 0.1, None),
    (-99.699, 1.0, 1.68893),
    (86.995, 5.581, 1.72916),
    (-19.782, 28.853, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 0.004429744, None),  # 12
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
