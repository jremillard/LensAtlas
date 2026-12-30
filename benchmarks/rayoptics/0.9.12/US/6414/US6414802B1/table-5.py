"""Compact plastic camera lens, f = 8.709 mm, F/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.44  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.010789, 0.000437, 3.4575e-05, 8.5312e-06),
    2: (0.0, 0.008419, 8.2533e-05, 8.7405e-05, -6.4345e-06),
    4: (0.0, 0.002926, 0.000486, 5.2554e-06, 1.9254e-06),
    5: (-0.5, 0.003504, 7.6571e-05, 0.000364, -4.536e-05),
    6: (0.0, 0.004121, 0.002268, 0.000353, 2.1025e-05),
    7: (0.0, -0.009885, 0.00066, 7.187e-05, -1.1261e-05),
    8: (0.0, -0.003873, -7.1717e-05, 4.572e-05, -2.1033e-06),
    9: (0.0, 0.004438, 0.000142, -1.163e-05, 2.0009e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.702181, 0.993383, 1.492067),  # 1
    (-3.057447, 3.503, None),
    (0.0, 1.526, None),
    (5.478221, 2.593481, 1.492067),
    (-5.441035, 1.255, None),  # 5
    (-2.181334, 1.0, 1.590088),
    (21.138383, 0.8, None),
    (7.220047, 2.505124, 1.492067),
    (-3.781015, 1.28, None),
    (0.0, 0.5, 1.518721),  # 10
    (0.0, 0.0, None),
    (0.0, 1.4, 1.55),
    (0.0, 0.0, None),
    (0.0, 1.0, 1.518721),
    (0.0, 3.096984, None),  # 15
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
