"""Projection lens, 9 elements, 20.09 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (18.273463, 5.92629e-06, -4.31832e-09, 2.5794e-12, -3.65463e-16),
    2: (3.707776, 5.94675e-06, -7.12662e-09, 6.23619e-12, -1.97372e-15),
    17: (-30.0, 4.11329e-06, -1.68705e-08, -3.32521e-12, 1.17636e-14),
    18: (30.0, 5.29834e-06, -8.01132e-09, -7.85035e-12, 1.46477e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (167.2181, 7.0, 1.49091),  # 1
    (141.49277, 0.3, None),
    (81.21689, 2.0, 1.6968),
    (33.36225, 6.08, None),
    (61.73065, 2.0, 1.61293),  # 5
    (48.27901, 2.41, None),
    (75.78143, 2.0, 1.63854),
    (35.19476, 55.0, None),
    (41.59238, 3.5, 1.69894),
    (-640.52751, 2.1, None),  # 10
    (0.0, 26.19, None),
    (-29.72193, 2.11, 1.78472),
    (31.79942, 12.65, 1.6968),
    (-58.28475, 0.5, None),
    (49.22762, 15.0, 1.6485),  # 15
    (-68.02103, 0.3, None),
    (84.67134, 2.83, 1.49091),
    (516.66369, 6.0, None),
    (0.0, 38.0, 1.5168),
    (0.0, 9.14281, None),  # 20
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
