"""Miniature camera lens, 6 elements, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.4874, 0.0054663, 0.015103, -0.026563, 0.035039, -0.029321, 0.013405, -0.0028776),
    2: (-6.0738, -0.092984, 0.32755, -0.53744, 0.50322, -0.27315, 0.072623, -0.0065705),
    3: (0.26641, -0.21627, 0.47087, -0.85542, 0.93011, -0.60636, 0.22047, -0.034508),
    4: (0.36582, -0.12952, 0.26909, -0.58109, 0.75009, -0.62642, 0.30585, -0.063937),
    5: (34.896, -0.019775, 0.20046, -0.44169, 0.59819, -0.50812, 0.23655, -0.045111),
    6: (9.8957, -0.33744, 0.90098, -1.5996, 1.8992, -1.3568, 0.53223, -0.087805),
    7: (-19.691, -0.030852, 0.10635, -0.22845, 0.25754, -0.15627, 0.050169, -0.006863),
    8: (0.38147, -0.0356, -0.0095044, 0.0075027, -0.0035825, 0.0018267, -0.00059813, 6.2123e-05),
    9: (-49.839, -0.022644, 0.0088506, 0.025215, -0.01955, 0.0066121, -0.0013399, 0.00011983),
    10: (-0.39693, -0.051212, 0.079348, -0.079515, 0.063174, -0.025918, 0.0050219, -0.00037107),
    11: (-9.8973, -0.13414, 0.043841, -0.0092773, 0.0014547, -0.00015341, 9.2989e-06, -2.4065e-07),
    12: (-5.1812, -0.072052, 0.021601, -0.0047627, 0.00068972, -6.2125e-05, 3.063e-06, -6.0975e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.909, 0.545, 1.5444),  # 1
    (2.763, 0.06, None),
    (2.172, 0.22, 1.67),
    (1.855, 0.203, None),
    (8.155, 0.3, 1.5444),  # 5
    (7.271, 0.06, None),
    (1.984, 0.56, 1.6153),
    (2.599, 0.463, None),
    (-7.378, 0.528, 1.5444),
    (-2.947, 0.984, None),  # 10
    (2.46, 0.565, 1.5438),
    (1.425, 0.34, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.712, None),  # 14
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
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
