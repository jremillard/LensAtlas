"""Reproduction lens, 6 elements, 20.373 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000194444, 1.90265e-06, 3.57879e-08, 1.19522e-10),
    3: (0.0, 0.000925694, -6.94114e-06, 4.51781e-06, -3.80294e-07),
    5: (0.0, -0.000799162, -9.18788e-05, 1.31807e-05, -2.01982e-06),
    10: (0.0, 9.42068e-05, -6.93578e-07, 3.73858e-09, -9.48401e-12),
    12: (0.0, -4.42217e-05, -1.55545e-08, 6.03535e-11, -1.49961e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.899, 3.114, 1.69661),  # 1
    (42.428, 1.5, 1.85504),
    (10.714, 1.448, None),
    (0.0, 0.131, None),
    (-18.208, 2.79, 1.69417),  # 5
    (-12.864, 0.1, None),
    (-21.737, 4.079, 1.62033),
    (-6.052, 6.151, None),
    (-8.7, 1.5, 1.69417),
    (-47.557, 7.971, None),  # 10
    (-189.311, 1.577, 1.53088),
    (74.483, 2.4436, None),  # 12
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
