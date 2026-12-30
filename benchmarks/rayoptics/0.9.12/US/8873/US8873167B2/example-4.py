"""Wide-angle camera lens without ghost images, f/2.2, example 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.069  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0048044, -0.00023557, -1.0578e-05, 6.7819e-07),
    4: (0.0, 0.0040596, 0.0026348, -0.00027771, 0.0),
    11: (0.0, -0.015301, 0.0025565, 0.0, 0.0),
    12: (0.0, 0.0041738, -0.00076123, 0.00047045, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.331, 0.8, 1.773),  # 1
    (3.435, 2.103, None),
    (39.2, 0.7, 1.535),
    (2.305, 2.592, None),
    (0.0, 1.897, 1.847),  # 5
    (-5.117, 0.624, None),
    (0.0, 0.929, None),
    (12.9, 1.976, 1.883),
    (-2.2, 0.4, 1.923),
    (0.0, 0.155, None),  # 10
    (15.366, 1.492, 1.535),
    (-2.786, 2.829, None),
    (0.0, 0.4, 1.516),
    (0.0, 0.066, None),  # 14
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
