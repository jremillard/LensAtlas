"""Projection television lens with gap for a mirror, 40 mm F/4.5, embodiment 23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.768377, 3.36042e-07, -1.6769e-10, -5.35577e-14, 3.18776e-17),
    6: (-0.387362, -7.71756e-07, 3.11739e-10, -1.08533e-12, 2.39659e-16),
    7: (-221.366534, -8.12804e-07, 5.72113e-09, -2.03842e-11, 2.49052e-14),
    8: (0.73206, 1.77862e-07, 1.19981e-09, 1.68784e-12, -2.51716e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (180.68905, 22.0, 1.6968),  # 1
    (206.04152, 0.2, None),
    (110.37469, 5.0, 1.61293),
    (53.37385, 16.72, None),
    (104.95392, 4.03, 1.5254),  # 5
    (36.18085, 107.92, None),
    (438.02979, 35.0, 1.49154),
    (-73.74918, 1.0, None),
    (0.0, 88.88, None),
    (-259.71093, 5.28, 1.80518),  # 10
    (77.08544, 21.5, 1.72916),
    (-130.52172, 0.2, None),
    (966.10879, 7.5, 1.6968),
    (-290.87101, 0.2, None),
    (192.38328, 8.0, 1.6968),  # 15
    (8665.28884, 20.0, None),
    (0.0, 71.0, 1.5168),
    (0.0, 16.48306, None),  # 18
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
