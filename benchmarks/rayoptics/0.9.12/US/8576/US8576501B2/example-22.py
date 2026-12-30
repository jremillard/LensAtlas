"""Wide-angle lens, 7 elements, 1.073 mm, f/4.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.054  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-5.4, 0.020043, -0.0078511, 0.0011954, -6.7479e-05),
    4: (-1.3637, 0.096625, -0.060707, 0.0076455, 0.0025856),
    5: (0.0, 0.014884, -0.014574, 0.0053641, 0.0),
    6: (0.0, 0.11058, 0.048626, 0.027054, 0.0),
    7: (0.0, 0.069286, -0.0053877, -0.019094, -0.055597),
    8: (0.0, 0.23802, -0.26201, 0.20775, 0.19167),
    10: (0.0, 0.20877, -0.45908, 0.12497, 0.20095),
    11: (-2.0, -0.27392, 0.23718, -0.057976, -0.078424),
    12: (0.0, -0.17291, 0.61696, -0.28678, 0.010266),
    13: (0.0, -0.045045, 0.10183, -0.0093934, -0.009652),
    14: (0.0, -0.032399, 0.0022703, 0.0040425, -0.00060866),
    15: (0.0, -0.017582, 0.0026262, -0.0027336, 0.00076944),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.515, 0.9, 1.83481),  # 1
    (2.349, 2.056, None),
    (-6.196, 1.009, 1.53048),
    (1.576, 0.569, None),
    (2.751, 1.971, 1.632),  # 5
    (-39.794, 0.208, None),
    (38.176, 1.053, 1.53048),
    (-1.126, 0.0, None),
    (0.0, 0.322, None),
    (-5.579, 1.053, 1.53048),  # 10
    (-1.113, 0.1, None),
    (-1.122, 1.032, 1.632),
    (12.081, 0.1, None),
    (3.788, 1.111, 1.53048),
    (-11.37, 0.4, None),  # 15
    (0.0, 0.5, 1.5168),
    (0.0, 0.1, None),  # 17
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[14:-1])
print(json.dumps(out))
