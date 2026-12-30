"""Camera lens, 7 elements, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -0.000147, -4.62e-07, 2.66e-09),
    6: (0.0, -0.000245, -1.37e-06, -1.11e-08),
    14: (0.0, -3.08e-05, 7.85e-08, -2e-10),
    15: (0.0, 2.08e-05, 4.59e-08, 1.9e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.71, 7.318, 1.775),  # 1
    (55.137, 0.1, None),
    (20.0, 1.632, 1.519),
    (10.004, 2.135, None),
    (14.141, 3.145, 1.828),  # 5
    (7.772, 4.323, None),
    (0.0, 3.753, None),
    (-12.737, 4.755, 1.807),
    (-15.557, 0.1, None),
    (34.976, 4.657, 1.807),  # 10
    (-20.093, 0.443, None),
    (-20.152, 1.2, 1.746),
    (23.212, 0.588, None),
    (22.585, 7.179, 1.696),
    (-17.515, 3.0, None),  # 15
    (0.0, 0.4, 1.518),
    (0.0, 3.0, None),
    (0.0, 0.5, 1.518),
    (0.0, 11.771, None),  # 19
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
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
