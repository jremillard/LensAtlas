"""Projection television lens with liquid cooling, 90.28 mm F/1, lens 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-14.89825, -7.47696e-07, -7.73792e-10, 3.4488e-13, -3.75545e-17),
    2: (5.5688664, -1.09894e-06, 5.28791e-10, -2.05281e-13, 4.66837e-17),
    3: (-2316.3117, 2.5445e-06, 5.62992e-10, -3.61632e-13, 5.4432e-17),
    4: (11.690594, 1.79735e-06, 4.46261e-11, -1.10792e-13, 6.60349e-18),
    7: (22.120667, -5.4563e-07, -1.2545e-10, 1.70354e-14, -1.41437e-17),
    8: (-719.5589, -1.28076e-06, 1.68255e-10, -1.91393e-13, 3.00716e-17),
    9: (-15.3, -4.49218e-07, 1.60071e-09, -1.19463e-12, -5.83877e-17),
    10: (0.0, 1.58758e-06, 2.05251e-09, -9.15005e-13, 5e-17),
    11: (-0.5923559, -1.9195e-06, 1.26443e-09, -7.45525e-13, 2.90386e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (115.67, 8.874, 1.49334),  # 1
    (335.03, 17.162, None),
    (-1054.4, 9.2, 1.49334),
    (-261.89, 5.8105, None),
    (71.717, 22.7, 1.59137),  # 5
    (-325.88, 2.267, None),
    (-290.07, 4.0, 1.5889),
    (5000.0, 9.3, None),
    (928.7, 8.4, 1.49334),
    (-336.67, 30.189, None),  # 10
    (-54.636, 3.405, 1.49334),
    (-58.0, 11.49, 1.44704),
    (0.0, 14.1, 1.56232),
    (-350.0, 0.0, None),  # 14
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
