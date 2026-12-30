"""Camera lens, 4 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    4: (0.727756, -0.00132518, 0.0, 1.80317e-06, 1.29636e-07, -1.31328e-09, -8.80417e-11, -1.88673e-12, -3.01311e-14, -4.25894e-16),
    7: (-0.0321404, -0.0064055, 0.0, 2.42588e-06, 1.3486e-07, -5.85913e-09, -2.13561e-10, -4.67139e-12, -8.47291e-14, -1.38483e-15),
    8: (-1.33261, 0.00368391, 0.0, -5.94307e-06, -1.12697e-07, -2.86277e-09, -2.51163e-11, -8.08864e-12, 7.5048e-14, 1.04768e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (25.456, 8.33, 1.60311),  # 1
    (51.919, 3.17, None),
    (-83.159, 2.0, 1.84666),
    (53.357, 3.0, None),
    (44.786, 7.33, 1.63636),  # 5
    (-52.854, 25.91, None),
    (-16.932, 2.67, 1.492),
    (-19.318, 41.42, None),  # 8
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^1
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
