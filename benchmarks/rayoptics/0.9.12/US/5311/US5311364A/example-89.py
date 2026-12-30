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
    6: (0.023181, -2.26235e-05, 1.21559e-08, -4.49105e-09, 5.09494e-11),
    10: (0.001269, 8.51319e-09, -3.0463e-09, 8.54878e-11, 1.48194e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.064, 5.988, 1.72916),  # 1
    (117.16, 2.101, 1.78472),
    (43.094, 0.1, None),
    (13.184, 3.094, 1.84666),
    (9.515, 10.304, None),  # 5
    (-10.558, 3.314, 1.74077),
    (-15.515, 0.1, None),
    (-104.164, 1.0, 1.68893),
    (86.842, 5.998, 1.72916),
    (-19.111, 28.037, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.109091, None),  # 12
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
