"""Camera lens, 4 elements, 6.26 mm, f/3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-24.8751, 0.00888268, -0.000874691, 2.32983e-05, 1.28404e-07),
    2: (1.86308, 0.00844777, 0.000301853, -2.29202e-07, 1.29847e-08),
    9: (-0.979981, -0.00194599, -0.000144249, 1.55436e-05, -1.91172e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (47.787, 0.6, 1.56865),  # 1
    (3.4, 0.45, None),
    (0.0, 0.9, None),
    (4.675, 1.95, 1.834),
    (-4.675, 0.576, None),  # 5
    (-3.392, 0.5, 1.84666),
    (7.127, 0.216, None),
    (59.243, 1.8, 1.69098),
    (-3.062, 6.02, None),
    (0.0, 1.3, 1.5168),  # 10
    (0.0, -0.0006584949, None),  # 11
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
