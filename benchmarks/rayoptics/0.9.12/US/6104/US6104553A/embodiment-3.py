"""Wide-angle lens for a small camera, 2 plastic lenses, 4.18 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0005025054, 8.524653e-08, 4.286111e-10, 7.110298e-13),
    2: (0.0, 0.001699437, -1.4291e-06, 2.899715e-10, 6.909234e-13),
    3: (0.0, -0.001170617, -1.66898e-07, -5.359315e-10, -8.796847e-13),
    4: (0.0, 0.006636607, -3.289664e-07, -5.503923e-10, -8.890365e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (24.252, 4.0, 1.52832),  # 1
    (2.363, 4.0, None),
    (4.162, 4.0, 1.49217),
    (-3.603, 1.0, None),
    (0.0, 1.8, 1.51825),  # 5
    (0.0, 4.771995, None),  # 6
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
out["bf_air"] = None  # this program cannot calculate it
out["f1_over_f"] = None  # this program cannot calculate it
print(json.dumps(out))
