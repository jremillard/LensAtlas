"""Miniature camera lens, 4 elements, 4.527 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.784, 0.0018251, -0.012618, -0.065211, 0.043236, -0.03515, 0.0),
    2: (20.506, -0.034898, -0.07211, -0.0066523, 0.092343, -0.057511, 0.0),
    3: (0.0, 0.063988, -0.093312, 0.044775, 0.13317, -0.07623, 0.0),
    4: (17.235, 0.077353, -0.063338, 0.0058386, 0.038186, -0.016348, 0.0),
    5: (-5.9252, -0.13951, 0.0069603, -0.062959, 0.10194, -0.076569, 0.0),
    6: (-0.74952, 0.01847, -0.023288, 0.017085, 0.002451, 7.2954e-05, 0.0),
    7: (-23.215, -0.088328, 0.030437, -0.0049281, 0.00040738, -1.2326e-05, -3.9335e-07),
    8: (-10.372, -0.054217, 0.011467, -0.0024241, 0.0002666, -1.1931e-05, -3.9225e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.878, 0.7, 1.583),  # 1
    (-6.551, 0.1, None),
    (-10.613, 0.4, 1.614),
    (4.335, 0.84, None),
    (-1.303, 0.42, 1.614),  # 5
    (-1.475, 0.17, None),
    (2.69, 0.9, 1.544),
    (2.001, 0.3, None),
    (0.0, 0.145, 1.517),
    (0.0, 1.09511, None),  # 10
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
