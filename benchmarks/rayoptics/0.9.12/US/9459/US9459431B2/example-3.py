"""Wide-angle lens, 4 elements, 2.241 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-3.48666, -0.01033, -0.0009, 0.00029, -1.41e-05, 3.82e-08),
    2: (-0.64063, -0.02123, -0.09567, 0.064153, -0.02325, 0.00366),
    3: (1.454033, -0.12575, -0.06248, 0.105835, -0.05905, -1.35e-10),
    5: (-1.55905, -0.30333, -0.05131, 0.640072, -0.4416, 1.73e-10),
    6: (-25.4191, -0.11908, -0.05718, 0.119009, -0.05171, 0.00444),
    7: (-4.56782, -0.04369, -0.00995, 0.00981, -0.00239, 0.000143),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.9743, 0.8, 1.53048),  # 1
    (1.309, 0.8918, None),
    (2.8298, 0.8, 1.53048),
    (0.0, 1.0391, 1.53048),
    (-1.4752, 0.2, None),  # 5
    (2.5485, 0.8, 1.632),
    (2.2141, 1.4999, None),  # 7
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
