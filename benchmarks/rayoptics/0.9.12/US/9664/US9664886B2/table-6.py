"""Tube lens with aspheres, 7 elements, 180 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8
    1: (-2.0, 0.000227, 1.64e-06, 1.2e-09, 1.02e-12),
    2: (-0.0716, 7.2e-05, 1.75e-06, 1.41e-09, 1.29e-12),
    9: (-0.1061, 0.000332, 3.98e-06, -6.42e-09, 4.6e-12),
    10: (0.0, -0.00039518, 3.36e-06, -7.13e-09, 4.42e-12),
    11: (0.0, -9.02e-05, 4.16e-08, 1.62e-09, -1.27e-12),
    12: (0.0, 7.75e-05, 1.17e-07, 3.29e-09, -2.4e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (102.094, 8.64, 1.497),  # 1
    (430.3744, 2.5322, None),
    (40.6782, 14.02, 1.497),
    (-1456.2435, 5.9978, 1.51633),
    (31.4159, 19.7771, None),  # 5
    (-71.3563, 8.012, 1.72047),
    (-352.2736, 7.8017, 1.43875),
    (-73.5208, 14.6525, None),
    (-802.0276, 5.8765, 1.43875),
    (-159.9876, 0.2926, None),  # 10
    (102.985, 16.3333, 1.834),
    (167.4128, 111.8960111, None),  # 12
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
out["bf"] = focus(lens)
print(json.dumps(out))
