"""Camera lens, 3 elements, 5.62 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0005491421, 8.891758e-07, -2.265144e-10, 2.292715e-12),
    2: (0.0, 0.003796533, -3.1582e-07, -1.899757e-10, -6.627839e-13),
    3: (0.0, -0.0007216721, -7.96463e-07, -3.483494e-10, -7.089969e-13),
    4: (0.0, -4.793157e-05, 1.0961e-06, 1.800984e-10, -7.936574e-13),
    5: (0.0, -0.0007216721, -7.96463e-07, -3.483494e-10, -7.089969e-13),
    6: (0.0, -4.793157e-05, 1.0961e-06, 1.800984e-10, -7.936574e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.748, 1.6, 1.49217),  # 1
    (5.475, 1.1, None),
    (15.237, 2.7, 1.49217),
    (-5.524, 0.2, None),
    (15.237, 2.7, 1.49217),  # 5
    (-5.524, 4.0, None),
    (0.0, 1.0, 1.51825),
    (0.0, 3.629542, None),  # 8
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
