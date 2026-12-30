"""Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (46.036429, 1.03407e-07, -2.301e-12, -3.88917e-17, 1.30263e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (809.71244, 16.07, 1.49154),  # 1
    (809.71734, 0.99, None),
    (220.68091, 17.06, 1.6968),
    (965.56137, 0.2, None),
    (1033.03613, 5.08, 1.61293),  # 5
    (59.85684, 18.67, None),
    (162.7627, 4.49, 1.63854),
    (61.41639, 104.66, None),
    (256.85666, 30.0, 1.80518),
    (-177.35439, 1.63, None),  # 10
    (0.0, 67.56, None),
    (-123.58094, 12.08, 1.80518),
    (73.62199, 22.25, 1.72916),
    (-99.09597, 0.2, None),
    (858.68817, 22.98, 1.6968),  # 15
    (-212.31665, 0.2, None),
    (199.27482, 21.65, 1.6968),
    (0.0, 20.0, None),
    (0.0, 71.0, 1.5168),
    (0.0, 16.56278, None),  # 20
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
