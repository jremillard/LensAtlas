"""Wide-angle projection lens for a mirror chip, 7.14 mm, F/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.36  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-0.90018, -1.77889e-05, -2.93396e-08, -9.57305e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (47.3104, 2.3, 1.623),  # 1
    (24.959, 8.1185, None),
    (40.799, 1.7, 1.6584),
    (19.9337, 7.0755, None),
    (26.3703, 2.5, 1.5305),  # 5
    (11.9003, 58.3771, None),
    (96.4767, 2.0667, 1.7552),
    (-270.38, 0.21, None),
    (29.7091, 3.4743, 1.5814),
    (876.724, 12.8879, None),  # 10
    (0.0, 2.5627, None),
    (-33.4387, 1.0, 1.8061),
    (17.9191, 3.1606, 1.4875),
    (-24.2685, 12.5915, None),
    (-134.998, 1.0, 1.8061),  # 15
    (26.1054, 5.9772, 1.4875),
    (-26.6334, 0.2, None),
    (32.6139, 4.3393, 1.4875),
    (-82.5484, 0.2, None),
    (78.6429, 3.433, 1.497),  # 20
    (-50.6129, 2.0083, None),
    (0.0, 21.41, 1.5168),
    (0.0, 3.5, None),
    (0.0, 3.0, 1.5085),
    (0.0, 0.5, None),  # 25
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
