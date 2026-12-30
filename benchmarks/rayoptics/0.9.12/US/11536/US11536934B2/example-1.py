"""Camera lens, 13 elements, 35 mm, f/1.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 4.07224e-07, -3.23862e-10, -1.3738e-12, 0.0),
    23: (0.0, -4.16203e-05, 3.02674e-08, 5.33482e-11, -9.11642e-13),
    24: (0.0, -1.05083e-05, 5.12526e-08, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (43.023, 1.5, 1.497),  # 1
    (25.527, 11.34, None),
    (127.985, 1.8, 1.437),
    (36.531, 9.07, None),
    (-98.026, 2.0, 1.80809),  # 5
    (136.852, 7.01, 1.88202),
    (-66.13, 5.0, None),
    (58.243, 4.57, 2.00069),
    (460.112, 2.0, None),
    (100.0, 10.0, 1.437),  # 10
    (-43.679, 2.0, 1.64769),
    (29.025, 4.0, None),
    (38.101, 11.74, 1.55032),
    (-42.169, 0.0, None),
    (0.0, 2.0, None),  # 15
    (207.159, 1.5, 1.437),
    (28.646, 10.1, None),
    (30.139, 7.17, 1.72916),
    (-135.982, 2.0, None),
    (74.384, 2.0, 1.90366),  # 20
    (24.687, 6.21, 1.497),
    (-500.0, 10.48, None),
    (-25.008, 1.5, 1.497),
    (-200.217, 9.0, None),
    (0.0, 1.6, 1.51633),  # 25
    (0.0, 1.0, None),  # 26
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[23:-1])
print(json.dumps(out))
