"""Projection television lens, 100 mm F/1.3, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1700.98  # of the object

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, -0.00037574, -2.9758e-07, -1.4928e-10, -2.4235e-14, -3.5727e-19, -9.8531e-22, 2.9617e-26, -1.6784e-30),
    5: (0.0, 0.0020962, 5.759e-07, 1.0025e-10, 1.4617e-14, -3.1816e-19, -1.632e-21, -3.6318e-24, 5.1274e-29),
    8: (0.0, -0.017554, 8.5381e-06, -4.7541e-09, -1.4242e-12, 1.8952e-15, 4.5919e-19, -7.0795e-22, 1.4766e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (71.71, 21.7, 1.589),  # 1
    (0.0, 0.1, None),
    (71.67, 18.1, 1.491),
    (-131.27, 1.8, 1.592),
    (74.64, 45.7, None),  # 5
    (97.55, 15.8, 1.589),
    (-135.0, 32.4, None),
    (0.0, 1.9, 1.491),
    (0.0, 3.1, None),
    (0.0, 4.2, 1.536),  # 10
    (0.0, 0.0, None),  # 11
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
                coefs=[*terms],  # starts with r^2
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
