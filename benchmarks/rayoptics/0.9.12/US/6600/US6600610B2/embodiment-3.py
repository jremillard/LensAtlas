"""Camera lens, 5 elements, 100 mm, f/3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.234032, 1.187e-07, -9.4358e-12, 1.2098e-14, 3.0603e-19),
    4: (-0.038143, -6.0514e-07, -1.5922e-10, -2.6199e-15, 8.9792e-20),
    6: (0.41751, -2.2214e-07, -4.2324e-10, 5.3819e-15, 1.2619e-19),
    7: (0.079966, 2.4837e-06, -4.2395e-10, -2.8358e-15, 9.6267e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (172.1359, 2.5584, 1.51823),  # 1
    (32.0124, 3.3381, None),
    (28.9296, 10.0158, 1.49023),
    (343.9777, 24.3806, None),
    (0.0, 12.7916, None),  # 5
    (-24.2396, 2.8005, 1.58364),
    (-1468.4269, 0.0414, None),
    (294.7299, 10.2332, 1.77252),
    (-31.3387, 0.4502, None),
    (35.3904, 6.9074, 1.713),  # 10
    (32.0783, 89.352525, None),  # 11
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
