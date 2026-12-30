"""Camera lens on a curved detector, second version, 1.55 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.078  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    1: (0.0, 0.0, 0.225, -0.4318, 0.6808, -0.02055),
    2: (0.0, 0.0, -1.061, 0.3197, 0.5032, -5.994),
    3: (0.0, 0.4526, -2.59, -6.733, 30.26, -61.37),
    4: (0.0, 0.8957, -1.11, -1.19, -0.6586, -51.21),
    5: (0.0, 0.0, 1.001, 11.47, -68.45, 104.9),
    6: (0.0, 0.0, -7.732, 39.18, -105.8, 120.9),
    7: (0.0, 0.5053, -0.3366, -3.796, 10.64, -8.267),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.86985, 0.26457, 1.37),  # 1
    (0.69585, 0.49044, 1.62),
    (0.59384, 0.09378, 1.37),
    (1.07192, 0.35286, 1.62),
    (1.89355, 0.68279, 1.37),  # 5
    (-1.2097, 0.14803, 1.62),
    (-54.165, 0.19532, 1.37),  # 7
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["image"] = focus(lens)
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
