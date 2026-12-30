"""Symmetric wide-angle copying lens, 140 mm F/10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.1643e-08, -7.0937e-12, -9.6721e-15, 1.0735e-16, 0.0),
    2: (0.0, 1.6835e-18, 7.7078e-19, 3.8007e-19, 4.4203e-17, 2.0398e-19),
    16: (0.0, -1.6835e-18, -7.7078e-19, -3.8007e-19, -4.4203e-17, -2.0398e-19),
    17: (0.0, 3.1643e-08, 7.0937e-12, 9.6721e-15, -1.0735e-16, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2668.3, 2.5, 1.584),  # 1
    (226.47, 0.6, None),
    (26.76, 6.5, 1.744),
    (46.13, 0.8, None),
    (29.83, 2.2, 1.683),  # 5
    (19.53, 3.6, None),
    (63.23, 3.2, 1.4914),
    (126.81, 4.5, None),
    (0.0, 4.5, None),
    (-126.81, 3.2, 1.4914),  # 10
    (-63.23, 3.6, None),
    (-19.53, 2.2, 1.683),
    (-29.83, 0.8, None),
    (-46.13, 6.5, 1.744),
    (-26.76, 0.6, None),  # 15
    (-226.47, 2.5, 1.584),
    (2668.3, 256.709, None),  # 17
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
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
