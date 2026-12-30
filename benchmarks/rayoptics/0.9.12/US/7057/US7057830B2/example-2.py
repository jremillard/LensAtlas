"""Cinema projection lens 47.5 mm F/1.7, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 6.01508e-08, 5.65724e-10, -2.23813e-12, 3.30861e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-784.753, 3.5, 1.5168),  # 1
    (37.095, 16.09, None),
    (1219.347, 10.16, 1.72916),
    (-73.026, 6.0, None),
    (0.0, 11.797, None),  # 5
    (35.655, 21.73, 1.6405),
    (-66.489, 4.056, None),
    (-42.288, 2.0, 1.5927),
    (28.976, 6.48, None),
    (-142.587, 2.0, 1.80809),  # 10
    (85.779, 2.16, None),
    (352.026, 7.57, 1.6405),
    (-52.233, 0.1, None),
    (65.539, 8.3, 1.755),
    (-81.787, 40.002, None),  # 15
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
out["bf"] = focus(lens)
print(json.dumps(out))
