"""Camera lens, 12 elements, 34.931 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -9.12283e-06, -1.58128e-08, -1.05413e-11, -2.82868e-13),
    16: (0.0, -1.66769e-05, -6.76994e-09, -2.71954e-11, -6.87133e-14),
    19: (0.0, -1.34442e-05, 5.25316e-09, 0.0, 0.0),
    20: (0.0, 3.82463e-06, -1.24179e-08, 1.98894e-11, -5.89532e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (89.678, 2.5, 1.7236),  # 1
    (30.058, 24.27, None),
    (-31.127, 2.0, 1.7637),
    (48.439, 13.22, 1.7277),
    (-44.935, 0.3, None),  # 5
    (110.238, 9.21, 1.93),
    (-93.297, 0.3, None),
    (40.391, 8.45, 1.7299),
    (386.035, 1.28, None),
    (417.255, 1.6, 1.7249),  # 10
    (43.165, 7.69, None),
    (0.0, 2.0, None),
    (39.348, 1.6, 1.93),
    (32.525, 13.33, None),
    (43.619, 4.31, 1.7308),  # 15
    (141.092, 4.34, None),
    (-32.155, 1.3, 1.8081),
    (119.706, 3.18, None),
    (69.704, 7.0, 1.7308),
    (-28.125, 3.49, None),  # 20
    (-40.91, 1.6, 1.93),
    (-99.981, 0.5, None),
    (-155.0, 4.54, 1.8074),
    (-46.877, 23.49, None),  # 24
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
