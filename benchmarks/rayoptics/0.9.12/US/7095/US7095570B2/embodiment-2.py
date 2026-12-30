"""Camera lens, 4 elements, 4.78 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (4.0464, -0.0096372, 0.0072983),
    2: (-1653.7, -0.0055816, 0.018873),
    4: (0.0042301, 0.017901, -0.0071867),
    5: (0.0, -0.021804, -0.010665),
    6: (-0.82163, 0.18614, 0.0073802),
    7: (-1.1681, 0.05498, 0.010262),
    8: (-7.5428, -8.9832e-05, -0.00013689),
    9: (-186170000000.0, 0.0094142, -0.0012653),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-7.73, 0.5, 1.5839),  # 1
    (-18.73, 0.05, None),
    (0.0, 0.05, None),
    (2.27, 1.2, 1.5256),
    (-4.91, 1.21, None),  # 5
    (-0.63, 0.5, 1.5839),
    (-1.09, 0.05, None),
    (3.27, 1.95, 1.5256),
    (59.09, 1.51, None),  # 9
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
