"""Camera lens, 6 elements, 3.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-1.91777, -0.00201, -0.00067, 4.3e-05),
    4: (0.92986, 0.000943, -0.00042, 4.2e-05),
    8: (-54.8172, -0.00195, 0.000545, -1.9e-05),
    9: (22.54924, -0.00936, 0.00013, 3.9e-05),
    10: (6.951181, -0.00204, -0.00157, 0.0),
    11: (-25.8172, 0.005009, -8.2e-05, -3.6e-05),
    12: (-8.66933, -0.00372, 0.000858, -3.1e-05),
    13: (1.441256, -0.00211, -0.00037, 6.6e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (56.928, 0.44, 1.7725),  # 1
    (2.144, 1.992, None),
    (6.165, 0.973, 1.6612),
    (6.799, 0.357, None),
    (0.0, -0.107, None),  # 5
    (8.707, 1.559, 1.755),
    (-3.864, 1.302, None),
    (17.83, 0.868, 1.5348),
    (-11.668, 0.147, None),
    (-8.12, 0.43, 1.6612),  # 10
    (5.421, 0.368, None),
    (3.671, 1.547, 1.5348),
    (-10.687, 0.5, None),
    (0.0, 0.4, 1.5168),
    (0.0, 2.675, None),  # 15
    (0.0, 0.4, 1.5168),
    (0.0, 0.15, None),  # 17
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
