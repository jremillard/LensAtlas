"""Camera lens, 4 elements, 1 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.1431, 4.9672, -4.2644, 5.148, 135.12),
    4: (-1.7219, 2.6841, 4.7214, -152.57, 392.75),
    8: (-3.4069, 3.1824, -17.944, 10.571, -36.334),
    9: (-2.6567, 4.725, -26.54, 16.592, 26.011),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.2672, 0.21474, 1.84666),  # 1
    (1.7472, 0.32888, None),
    (-0.4666, 0.27894, 1.4902),
    (-0.5653, 0.30941, None),
    (0.0, 0.15086, None),  # 5
    (-2.0764, 0.67664, 1.62299),
    (-0.6013, 0.02863, None),
    (0.4987, 0.17179, 1.4902),
    (0.4485, 0.57947, None),
    (0.0, 0.1861, 1.5168),  # 10
    (0.0, 0.005842, None),  # 11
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
