"""Symmetric wide-angle copying lens, 140 mm F/9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.7343e-08, -5.6912e-12, -8.7898e-15, 1.07e-16, 0.0),
    2: (0.0, 1.5866e-18, 4.7804e-19, 6.5249e-20, 4.625e-17, 2.0345e-19),
    16: (0.0, -1.5866e-18, -4.7804e-19, -6.5249e-20, -4.625e-17, -2.0345e-19),
    17: (0.0, 3.7343e-08, 5.6912e-12, 8.7898e-15, -1.07e-16, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-328.14, 2.337, 1.59551),  # 1
    (268.643, 1.402, None),
    (30.67, 7.166, 1.765),
    (57.481, 1.96, None),
    (39.596, 2.325, 1.683),  # 5
    (23.039, 2.914, None),
    (60.356, 3.476, 1.717),
    (129.525, 4.91, None),
    (0.0, 4.91, None),
    (-129.525, 3.476, 1.717),  # 10
    (-60.356, 2.914, None),
    (-23.039, 2.325, 1.683),
    (-39.596, 1.96, None),
    (-57.481, 7.166, 1.765),
    (-30.67, 1.402, None),  # 15
    (-268.643, 2.337, 1.59551),
    (328.14, 255.41, None),  # 17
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
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
