"""Camera lens, 3 elements, 4.32 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-6.2121236, -0.1421075, 0.0492583, -0.001896358, -0.001048479, 1.270435e-05),
    5: (-0.6119161, -0.009013852, 0.009477626, 0.004045367, -0.0004583173, 1.708697e-05),
    6: (-8.1022434, -0.05224621, 0.02471356, -0.005362617, 0.0003412775, 1.368477e-05),
    7: (-4.9418225, -0.04667482, 0.01469927, -0.0028585, 0.0002157729, -2.586001e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (3.146, 1.0, 1.713),
    (12.111, 1.1, None),
    (-1.55, 1.1, 1.50914),
    (-1.345, 0.2, None),  # 5
    (2.182, 1.0, 1.50914),
    (1.45, 1.158, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.3, None),  # 9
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
out["xp"] = None  # this program cannot calculate it
print(json.dumps(out))
