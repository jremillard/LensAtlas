"""Wide-angle lens for an image sensor, 5.15 mm, f/2.8, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.00055278, -2.0032e-05, 2.1245e-06, -8.0626e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.4595, 2.3, 1.84666),  # 1
    (73.2856, 0.25, None),
    (8.3092, 0.75, 1.48749),
    (2.633, 3.762, None),
    (0.0, 1.1, None),  # 5
    (-7.4826, 0.8, 1.84666),
    (10.0, 3.5, 1.72916),
    (-5.5677, 0.15, None),
    (10.1428, 3.6, 1.56384),
    (-8.6705, 1.5, None),  # 10
    (0.0, 1.6, 1.51633),
    (0.0, 2.02, 1.54771),
    (0.0, 1.65, None),
    (0.0, 0.75, 1.48749),
    (0.0, 1.199893, None),  # 15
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
