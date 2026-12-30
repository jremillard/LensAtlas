"""Camera lens, 5 elements, 23.6 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.258878, -0.0001286995, 3.754987e-06, -5.714172e-10, -3.407478e-10),
    2: (0.031273, -5.969693e-05, 2.782567e-06, 3.331902e-08, -7.266404e-10),
    9: (-0.3936861, -0.0001560224, -4.096215e-06, -2.393804e-08, -7.476841e-11),
    10: (-0.2076911, -4.92133e-05, -1.204118e-06, 3.382548e-08, 1.068403e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-21.838, 1.0, 1.5168),  # 1
    (-26.27, 0.1, None),
    (10.564, 3.3, 1.7725),
    (-95.303, 0.32, None),
    (-57.0, 0.81, 1.78471),  # 5
    (15.588, 3.15, None),
    (33.034, 2.0, 1.80501),
    (-47.655, 7.39, None),
    (-5.016, 1.1, 1.49023),
    (-7.992, 6.752465, None),  # 10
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
