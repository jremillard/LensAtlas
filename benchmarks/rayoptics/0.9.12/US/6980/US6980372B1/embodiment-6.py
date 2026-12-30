"""Compact camera lens of three plastic lenses, f/3.4, embodiment 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.1784, -0.3272, 13.38, -370.2, 5659.0),
    2: (10.98, 2.983, -21.62, 7146.0, -341700.0),
    5: (0.4747, 4.033, -768.1, 57750.0, -2042000.0),
    6: (-0.2898, 8.951, -22.04, 5.668, -819.5),
    7: (28.93, 0.5449, 0.9807, -9.957, 1.731),
    8: (-14.98, -5.362, 21.38, -44.49, 72.15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.29, 0.273, 1.525),  # 1
    (0.777, 0.0147, None),
    (0.0, 0.0082, None),
    (0.0, 0.0539, None),
    (-0.33, 0.2484, 1.583),  # 5
    (-0.448, 0.036, None),
    (2.623, 0.1969, 1.525),
    (1.602, 0.0769, None),
    (0.0, 0.0985, 1.5),
    (0.0, 0.1969, None),  # 10
    (0.0, -0.002844107, None),  # 11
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))
