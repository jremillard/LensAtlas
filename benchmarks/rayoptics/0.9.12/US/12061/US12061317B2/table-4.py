"""Camera lens, 6 elements, 4.881 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.0118, 0.000402, -3.52e-05, 9.29e-07, -1.15e-07, 1.82e-09),
    4: (-0.9914, 0.00216, -3.47e-05, -4.6e-06, -4.56e-07, 2.69e-08),
    5: (6.4835, -4.07e-05, 6.76e-05, -9.86e-06, 7.38e-07, -2.29e-08),
    6: (-8.8025, 0.000135, -2.68e-05, 1.77e-05, -1.86e-06, 7.75e-08),
    11: (0.4949, 0.00133, -6.9e-05, 1.36e-05, -1.17e-06, 3.1e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.0643, 1.5, 1.8),  # 1
    (4.9924, 2.2908, None),
    (6.5, 2.1808, 1.81),
    (3.7016, 5.9783, None),
    (11.434, 3.2988, 1.74),  # 5
    (-11.434, 0.1214, None),
    (0.0, 0.2641, None),
    (8.5, 5.0, 1.5),
    (-8.5, 0.8, 1.81),
    (8.8181, 1.9125, 1.52),  # 10
    (-11.5649, 1.0035, None),
    (0.0, 0.55, 1.62),
    (0.0, 1.5131, None),
    (0.0, 0.4, 1.52),
    (0.0, 3.5594, None),  # 15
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
