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
    3: (0.0297195, 0.00498558, 0.0, -1.11677e-06, -1.45536e-07, 4.08159e-09, 1.51845e-10, 3.38403e-12, 6.67456e-14, 1.27504e-15),
    7: (-0.078176, -0.00237403, 0.0, -7.21552e-07, -1.08063e-08, -1.17586e-10, -7.95713e-13, 2.52428e-15, 0.0, 5.23919e-18),
    8: (-1.09095, -5.34482e-05, -5.21884e-06, -5.28634e-06, -2.1052e-07, 5.27104e-10, 4.91287e-11, -1.10169e-11, -1.4002e-13, -7.29674e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (24.48, 8.33, 1.60311),  # 1
    (54.317, 3.24, None),
    (-50.564, 1.62, 1.84666),
    (74.154, 3.64, None),
    (70.278, 6.33, 1.62004),  # 5
    (-51.826, 21.77, None),
    (-16.427, 2.59, 1.492),
    (-24.45, 45.67, None),  # 8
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
