"""Infrared lens, 4 elements, 2.853 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-6.5773, 0.15843, -0.17707, 0.11092, -0.21334, 0.22615, -0.27894),
    4: (-112.42, -0.043452, -0.1552, 0.12185, -0.49657, 0.59533, -0.25551),
    5: (1.7359, -0.058098, -0.72591, 0.98246, -0.25189, 0.93169, -0.91004),
    6: (-0.38612, 0.62426, -1.8306, 2.1229, -1.3213, 0.91464, -0.35629),
    7: (-12.6, 0.65756, -1.5397, 1.8805, -1.968, 1.4189, -0.44245),
    8: (-18.991, -0.18488, 0.30786, -0.32318, 0.077491, 0.053237, -0.023297),
    9: (-0.98415, -0.36354, 0.18958, -0.10438, 0.041272, -0.008517, 0.000674),
    10: (-0.83364, -0.32663, 0.1242, -0.042199, 0.008644, -0.000839, 1.3e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.121, None),  # 1
    (0.0, -0.121, None),
    (1.658, 0.474, 1.6235),
    (7.506, 0.533, None),
    (-2.004, 0.3, 1.6235),  # 5
    (-1.974, 0.181, None),
    (-1.201, 0.539, 1.6235),
    (-1.717, 0.122, None),
    (0.956, 0.55, 1.6235),
    (0.987, 0.696, None),  # 10
    (0.0, 0.3, 1.517),
    (0.0, 0.365, None),  # 12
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
