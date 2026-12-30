"""Scanner reading lens, 6 elements, 43 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.00308, -1.88489e-07, 9.68848e-10, -2.08042e-12, -9.80886e-14),
    5: (0.003736, 1.21199e-06, 3.73261e-09, -4.5212e-10, -2.89756e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.404, 6.418, 1.72916),  # 1
    (97.014, 2.487, 1.78472),
    (37.756, 0.1, None),
    (13.491, 2.794, 1.84666),
    (9.893, 10.256, None),  # 5
    (-8.383, 2.421, 1.74077),
    (-11.014, 0.1, None),
    (-95.95, 1.0, 1.68893),
    (70.025, 5.603, 1.72916),
    (-20.192, 27.369, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.142919, None),  # 12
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
