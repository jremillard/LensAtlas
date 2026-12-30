"""Camera lens, 13 elements, 10.377 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.52  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-75.07691, 4.5764e-06, 2.15349e-12, -7.14138e-13, 3.70308e-16),
    2: (-1.01734, -4.89142e-06, 1.3694e-08, -1.45652e-11, 4.28218e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (88.734, 3.8, 1.49015),  # 1
    (32.175, 21.641, None),
    (-192.835, 2.0, 1.62041),
    (24.846, 68.0, None),
    (70.074, 3.0, 1.80609),  # 5
    (423.73, 1.8, None),
    (-59.297, 2.0, 1.6968),
    (42.668, 5.5, 1.64769),
    (-285.827, 6.0, None),
    (36.773, 3.5, 1.62004),  # 10
    (128.435, 3.5, None),
    (0.0, 15.946, None),
    (83.795, 2.0, 1.834),
    (36.728, 1.5, None),
    (82.024, 4.3, 1.497),  # 15
    (-76.736, 0.3, None),
    (46.611, 7.2, 1.497),
    (-25.532, 2.0, 1.80609),
    (111.738, 0.8, None),
    (210.224, 4.3, 1.497),  # 20
    (-138.279, 0.3, None),
    (59.664, 7.0, 1.497),
    (-58.356, 31.0, None),
    (65.0, 5.0, 1.834),
    (0.0, 16.41, None),  # 25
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
