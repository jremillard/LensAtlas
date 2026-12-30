"""Wide-angle lens, 4 elements, 0.567 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.028  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-23.3781, 0.266512, -0.271827, 0.163073, -0.0562573, 0.00888364, -0.000273299),
    4: (-2.2384, 2.57897, -4.6687, 32.7975, -109.736, -28.6011, 264.759),
    5: (-2.86036, 7.35985, -54.6684, 412.57, -1918.27, 3990.88, -3648.44),
    8: (-57.8612, 3.28238, -41.619, 346.096, -1627.14, 3940.66, -3815.56),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.8573, 0.15, 1.63244),  # 1
    (0.0, 0.3, 1.5168),
    (0.0, 0.059, 1.5229),
    (0.3037, 0.34, None),
    (0.3037, 0.415, 1.5229),  # 5
    (0.0, 0.3, 1.5168),
    (0.0, 0.085, None),
    (0.8009, 0.154, 1.5229),
    (0.0, 0.3, 1.5168),
    (0.0, 0.537, 1.5168),  # 10
    (0.0, 0.020386, None),  # 11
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
