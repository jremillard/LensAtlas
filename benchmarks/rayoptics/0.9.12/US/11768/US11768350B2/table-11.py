"""Miniature camera lens, 4 elements, 9.66 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.48  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (0.0, 0.00115, -0.000143, 0.00136, -0.0016, 0.000908, -0.000246, 2.6e-05),
    5: (0.0, 0.018, -0.00331, 0.000852, 0.000683, -5.05e-06, -0.000303, 8.39e-05),
    6: (0.0, -0.0114, 0.0175, -0.00301, -0.000868, 0.000187, -3.58e-06, 1.61e-05),
    7: (0.0, -0.064, 0.0366, -0.00899, -0.00167, -0.00171, 0.00155, -0.000318),
    8: (0.0, 0.0264, -0.0266, 0.00711, -0.00365, 0.000289, 0.0, 0.0),
    9: (0.0, -0.0206, -0.00654, -0.00822, 0.00805, -0.002, 0.0, 0.0),
    10: (0.0, -0.125, -0.011, -0.00619, 0.0141, -0.00463, 0.0, 0.0),
    11: (0.0, -0.0687, -0.0326, 0.0318, -0.0113, 0.00141, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.544, 1.6349),  # 1
    (0.0, 1.544, 1.6349),
    (0.0, 1.1194, None),
    (2.4809, 1.241, 1.535),
    (-10.005, 0.2107, None),  # 5
    (-5.9163, 0.6414, 1.615),
    (2.6451, 0.3611, None),
    (32.2309, 0.772, 1.6714),
    (-17.3757, 0.0618, None),
    (2.1068, 0.5981, 1.615),  # 10
    (2.3614, 4.31, None),
    (0.0, 0.21, 1.5441),
    (0.0, 1.1618, None),  # 13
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
