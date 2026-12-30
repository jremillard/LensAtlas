"""Camera lens, 11 elements, 1 mm, f/1.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    9: (-1.0, 0.0003018903),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.1254, 0.225586, 1.69766),  # 1
    (1.6774, 0.283246, None),
    (4.72183, 0.804452, 1.74855),
    (-6.03608, 0.202643, None),
    (2.3043, 0.151272, 1.78831),  # 5
    (0.9263, 0.65191, None),
    (-1.42395, 1.110675, 1.58725),
    (-2.48132, 0.557327, None),
    (34.75847, 0.333179, 1.58324),
    (-4.49128, 0.00592, None),  # 10
    (2.21649, 0.818633, 1.66838),
    (-15.46901, 0.257125, None),
    (-40.83014, 0.145921, 1.71241),
    (1.58895, 0.322577, None),
    (-23.68569, 0.10796, 1.80518),  # 15
    (1.8623, 0.664753, 1.6575),
    (-5.57027, 0.003278, None),
    (4.03129, 0.315353, 1.71228),
    (-6.81727, 0.001973, None),
    (2.15163, 0.360637, 1.70904),  # 20
    (0.0, 1.6723, None),  # 21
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
