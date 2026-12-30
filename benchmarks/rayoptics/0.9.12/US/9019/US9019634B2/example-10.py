"""Camera lens, 6 elements, 1.05 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.052  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    3: (-1.0, 0.02264099, 0.0098674636, 0.00094672569, -0.0032037994, 3.0629965e-05, 0.00015570189),
    4: (-1.0, 0.010116639, 0.030225304, 0.021775019, 0.0090362897, -0.0024509923, -0.0060958646),
    5: (-1.0, 0.0069279135, -0.0049059337, 0.0026546955, 0.0043318198, 0.0014690108, -0.0028401252),
    6: (-1.0, -0.0026611278, 0.0040795282, -0.0002472043, -0.00028088451, -0.00016063163, -4.260208e-05),
    12: (-1.0, -0.025049753, -0.0058822184, 0.0055505889, 0.0027285266, 0.00032719457, 0.00029205341),
    13: (-1.0, -0.0059254798, 0.029919005, 0.00065599273, -0.004029506, -0.00027386507, 0.0035738004),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.078, 1.0001, 1.7725),  # 1
    (3.5849, 2.41053, None),
    (-8.6418, 1.00002, 1.5339),
    (1.7529, 1.55171, None),
    (-17.3481, 1.30033, 1.6336),  # 5
    (-3.9473, 0.67095, None),
    (0.0, 0.20001, None),
    (3.2492, 2.00649, 1.755),
    (-3.1835, 0.40414, None),
    (-2.2631, 0.60198, 1.9229),  # 10
    (9.2061, 0.10004, None),
    (2.8017, 1.50009, 1.5339),
    (-1.9654, 0.5, None),
    (0.0, 0.5, 1.5168),
    (0.0, 1.12508, None),  # 15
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[12:-1])
print(json.dumps(out))
