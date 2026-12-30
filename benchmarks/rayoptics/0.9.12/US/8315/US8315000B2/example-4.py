"""Miniature camera lens, 4 elements, 4.74 mm, f/2.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-19.9996, -0.0273576, -0.00585376, -0.00569809, 0.00140914, 0.0),
    3: (0.894189, 0.000335912, 0.00492997, -0.00222157, 0.000439993, 0.0),
    4: (-5.65474, -0.0323668, 0.0153147, -0.00101472, -0.000123208, 0.0),
    5: (-3.39895, -0.011023, 0.00602376, 0.000353249, -8.9471e-05, 0.0),
    6: (-0.966898, 0.0292377, -0.0115388, 0.00216238, -0.000345669, 0.0),
    7: (-3.35097, -0.0229811, 0.00334138, -0.000342837, -7.7101e-05, 1.5376e-05),
    8: (-3.46863, -0.0394713, 0.00657952, -0.000997574, 0.000114879, -5.723e-06),
    9: (-4.41463, -0.022825, 0.00378798, -0.00056335, 4.5717e-05, -1.514e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (9.968, 1.2, 1.5891),
    (-2.407, 0.1, None),
    (4.29, 0.5, 1.8331),
    (2.037, 1.04, None),  # 5
    (-3.586, 1.29, 1.53175),
    (-1.391, 0.1, None),
    (3.542, 0.89, 1.53175),
    (1.224, 1.0, None),
    (0.0, 0.1, 1.5163),  # 10
    (0.0, 0.63, None),  # 11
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
