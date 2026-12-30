"""Two-lens disc objective, NA 0.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 650.0  # nm
STOP = 1  # not given in the patent
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.511722, 0.00219692, 0.000368856, -8.91366e-05, -8.89615e-06),
    2: (1.731246, 0.00452048, -0.00204044, -0.000927365, 0.000187339),
    3: (-0.247906, 0.00642644, -0.00116692, 0.00323202, -0.00105916),
    4: (0.0, 0.051672, -0.0514334, -0.011982, 0.0168253),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0, 1.72, 1.689867),  # 1
    (3.84433, 0.0, None),
    (2.0, 1.44, 1.689867),
    (6.18477, 0.559759, None),
    (0.0, 0.1, 1.581637),  # 5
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
