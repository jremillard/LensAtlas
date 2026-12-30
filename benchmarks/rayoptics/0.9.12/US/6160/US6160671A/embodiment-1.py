"""Wide-angle lens, 9 elements, 1 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.06852, 0.055871, -0.0046584, 0.00079567, 1.7362e-05),
    2: (0.0, 0.057345, -0.0021976, -0.00023895, -3.3313e-08),
    11: (0.0, -0.022042, 0.00048493, 1.8905e-05, 1.4778e-07),
    12: (0.0, 0.093418, 0.00045254, -3.3143e-05, -1.3049e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-8.19, 0.307, 1.50918),  # 1
    (-6.091, 0.108, None),
    (2.263, 0.184, 1.58913),
    (1.073, 0.528, None),
    (21.612, 0.153, 1.58144),  # 5
    (1.239, 1.223, None),
    (20.827, 0.134, 1.5168),
    (1.479, 0.48, 1.72342),
    (-2.881, 0.274, None),
    (0.0, 0.825, None),  # 10
    (-2.363, 0.23, 1.50918),
    (-2.109, 0.088, None),
    (-3.68, 0.142, 1.84666),
    (2.051, 0.614, 1.48749),
    (-1.601, 0.178, None),  # 15
    (7.757, 0.596, 1.62041),
    (-1.927, 0.855, None),
    (0.0, 2.109, 1.5168),
    (0.0, 0.0004468982, None),  # 19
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
