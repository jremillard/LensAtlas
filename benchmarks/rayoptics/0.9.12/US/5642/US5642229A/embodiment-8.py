"""Projection lens for a television tube, 142.4 mm, F/1.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2979.134  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (13.9957, 9.391e-09, -8.034e-12, -2.511e-16, 7.066e-20),
    4: (7.2491, 1.297e-07, -7.643e-12, 6.216e-16, -8.627e-20),
    7: (3.8184, -6.132e-08, -8.261e-13, -6.021e-15, 8.44e-19),
    8: (-8.8269, -1.166e-07, -2.137e-13, -2.224e-15, 6.832e-19),
    9: (-8.6052, -8.375e-07, 1.575e-10, -2.366e-13, 6.846e-17),
    10: (12.439, -8.929e-07, 1.214e-10, -2.262e-13, 6.555e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (139.111, 13.883, 1.5891),  # 1
    (242.301, 11.307, None),
    (861.722, 4.0, 1.492),
    (245.575, 54.71, None),
    (149.29, 25.514, 1.5891),  # 5
    (-326.068, 17.0, None),
    (227.954, 10.661, 1.492),
    (2650.844, 53.684, None),
    (195.047, 9.586, 1.492),
    (590.907, 24.224, None),  # 10
    (-67.664, 3.0, 1.62),
    (0.0, 11.0, 1.3997),
    (0.0, 11.0, 1.5374),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["f0_over_f1"] = None  # this program cannot calculate it
out["f2_over_f45"] = None  # this program cannot calculate it
print(json.dumps(out))
