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
    4: (0.725325, -0.00131967, 0.0, 1.7411e-06, 1.34599e-07, -1.34157e-09, -8.89012e-11, -1.89352e-12, -3.00895e-14, -4.23323e-16),
    7: (-0.0466942, -0.00579375, 0.0, 2.65155e-06, 1.40033e-07, -5.6191e-09, -2.07345e-10, -4.54632e-12, -8.25215e-14, -1.34896e-15),
    8: (-1.34941, 0.00408619, 0.0, -5.98342e-06, -1.1139e-07, -2.73571e-09, -1.87242e-11, -7.72103e-12, 8.06903e-14, 1.21083e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (25.548, 8.19, 1.60311),  # 1
    (52.055, 3.34, None),
    (-84.113, 2.0, 1.84666),
    (53.641, 3.01, None),
    (45.062, 7.35, 1.63636),  # 5
    (-53.161, 25.98, None),
    (-16.964, 2.67, 1.492),
    (-19.364, 41.49, None),  # 8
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
