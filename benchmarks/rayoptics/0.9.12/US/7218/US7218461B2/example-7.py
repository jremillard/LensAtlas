"""Miniature camera lens, 3 elements, 3.83 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.094243, 0.019381, 0.017716, 0.014934, 0.096496, -0.18217, 0.14795),
    2: (5.6819, -0.023359, 0.42012, -1.5779, 1.2834, 3.544, 0.0),
    4: (1.421, -0.08814, 0.25885, -0.47383, -1.2581, 2.3552, 0.0),
    5: (-1.9317, -0.13781, 0.097245, -0.056871, 0.010997, 0.00089689, 0.0),
    6: (-1.5558, 0.098221, -0.019298, 0.00027987, 0.00023423, 0.00013779, -4.5924e-05),
    7: (-49.9, -0.075642, 0.025434, -0.0056435, 0.00053321, 8.9126e-05, -2.353e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.131, 0.84, 1.5318),  # 1
    (2.487, 0.11, None),
    (0.0, 0.47, None),
    (-1.091, 0.86, 1.5318),
    (-0.862, 0.43, None),  # 5
    (-2.089, 0.7, 1.583),
    (42.471, 0.4, None),
    (0.0, 0.09, 1.7415),
    (0.0, 0.557021, None),  # 9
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
