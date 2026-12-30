"""Projection television lens with liquid cooling, 100 mm F/0.99, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 851.8174  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.607149, -2.33232e-07, 4.65257e-11, -2.27747e-14, 1.42096e-18),
    2: (0.0, -4.52352e-08, 4.64427e-11, -1.93136e-14, 1.65208e-18),
    5: (-6.91543, -6.08408e-06, 2.09362e-09, -5.55175e-13, 8.50045e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (94.526, 19.29, 1.494),  # 1
    (-565.96, 65.31, None),
    (161.846, 14.03, 1.662),
    (-190.719, 49.08, None),
    (-44.623, 3.51, 1.494),  # 5
    (0.0, 4.74, 1.4),
    (0.0, 9.91, 1.507),
    (-2060.953, 0.0, None),  # 8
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
