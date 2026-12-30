"""Projection lens for a television tube, 102.4 mm, F/1.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.326, 9.67e-08, -3.72e-13, 4.35e-16, 8.75e-20),
    4: (0.01, 2.86e-07, 1.14e-10, -2.41e-14, 6.75e-18),
    8: (0.01, 6.6e-07, 1.64e-10, -3.32e-14, 3.27e-17),
    9: (0.01, -8.94e-07, -9.03e-10, 2.01e-12, -1.16e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (283.22, 9.104, 1.491),  # 1
    (665.151, 122.0, None),
    (64.748, 16.052, 1.491),
    (167.811, 6.168, None),
    (93.902, 19.654, 1.516),  # 5
    (-339.234, 24.306, None),
    (0.0, 5.0, 1.491),
    (4920.555, 27.314, None),
    (-46.061, 2.0, 1.491),
    (0.0, 4.983817, None),  # 10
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
