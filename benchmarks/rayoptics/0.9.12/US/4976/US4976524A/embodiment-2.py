"""Endoscope objective, 7 elements, 4.052 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (12.527, 0.0056565, 0.00010635, -4.5497e-06),
    2: (1.4332, 0.018488, -0.0019301, 0.00089778),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.2566, 0.7, 1.883),  # 1
    (3.1139, 3.6659, None),
    (-10.8451, 3.0, 1.697),
    (5.405, 3.0, 1.6727),
    (-5.405, 0.5, None),  # 5
    (0.0, 1.0, 1.51633),
    (0.0, 1.3, None),
    (15.344, 1.4, 1.53256),
    (-3.59, 0.5, 1.84666),
    (-6.018, 0.1, None),  # 10
    (7.054, 1.6, 1.72916),
    (-7.054, 0.5, 1.72825),
    (4.863, 1.8, None),
    (0.0, 3.5, 1.54869),
    (0.0, 7.718, 1.695),  # 15
    (0.0, 0.002, None),
    (0.0, 1.082, 1.695),
    (0.0, -1.357002, None),  # 18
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
