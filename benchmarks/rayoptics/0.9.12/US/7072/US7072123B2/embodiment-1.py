"""Camera lens, 3 elements, 100 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (0.0, 4.92991e-06, -7.83187e-08, 2.50919e-10, 1.31058e-11, -6.81459e-14, -2.74598e-15, -3.66954e-18, 1.00611e-18, 2.59926e-21, -3.39517e-22, 3.52483e-24, -1.12132e-26),
    4: (0.0, 0.0, -1.21244e-07, 0.0, 1.22558e-10, 0.0, -7.11993e-14, 0.0, 2.0364e-17, 0.0, -2.85987e-21, 0.0, 1.53995e-25),
    5: (0.0, 2.01572e-05, -4.01059e-07, -4.68207e-10, 8.91352e-11, 1.46585e-13, -1.40465e-14, -3.21433e-17, 1.06408e-18, 1.49572e-20, -1.98647e-22, 2.03867e-25, 2.59759e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (52.941, 25.8, 1.50842),  # 1
    (131.128, 7.57, None),
    (0.0, 13.18, None),
    (-26.712, 25.23, 1.50842),
    (-33.867, 2.24, None),  # 5
    (133.027, 42.06, 1.7725),
    (0.0, 14.02, None),
    (0.0, 14.02, 1.51872),
    (0.0, 33.85, None),  # 9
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
out["f1"] = None  # this program cannot calculate it
out["f3"] = None  # this program cannot calculate it
print(json.dumps(out))
