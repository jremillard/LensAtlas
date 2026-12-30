"""Camera lens, 9 elements, 1 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    11: (-1.0, -0.7934085),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.3325, 0.06327, 1.5827),  # 1
    (0.9281, 0.32654, None),
    (1.3301, 0.09243, 1.5481),
    (0.9281, 0.33507, None),
    (1.3016, 0.18569, 1.713),  # 5
    (-11.273, 0.08308, None),
    (-47.565, 0.1348, 1.713),
    (-2.0928, 0.00138, None),
    (0.7809, 0.18377, 1.713),
    (0.8332, 0.23576, None),  # 10
    (-6.91, 0.06768, 1.5481),
    (1.1271, 0.12765, None),
    (-1.1854, 0.04429, 1.8467),
    (1.3987, 0.19917, 1.7883),
    (-0.9416, 0.01706, None),  # 15
    (8.825, 0.10536, 1.7883),
    (-1.50293, 0.98567, None),  # 17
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
out["bf"] = focus(lens)
print(json.dumps(out))
