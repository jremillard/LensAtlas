"""Pickup lens for a small camera, 4 elements, 3.315 mm, f/3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.104, 0.00522, 0.00791, -0.006954, 0.004333),
    2: (0.0, -0.06185, 0.01315, 0.02472, -0.0144),
    5: (0.0, -0.05248, 0.002277, 0.077, -0.03259),
    6: (0.0, 0.04753, 0.046, -0.009776, 0.01911),
    7: (0.0, 0.1339, 0.02823, 0.0205, -0.04348),
    10: (-0.5752, 0.05063, 0.004741, -0.0002453, 0.0006564),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1.72, 0.72, 1.53),  # 1
    (-2.53, 0.35, None),
    (0.0, 0.05, None),
    (0.0, 0.04, None),
    (1.46, 0.81, 1.53),  # 5
    (-2.7, 0.27, None),
    (-1.23, 0.63, 1.583),
    (2.38, 0.036, None),
    (2.375, 1.4, 1.53),
    (-2.11, 0.7574, None),  # 10
    (0.0, 0.6, 1.523),
    (0.0, 0.9999665, None),  # 12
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
