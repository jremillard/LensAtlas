"""Camera lens, 4 elements, 4.5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (4.0292, -0.0092382, 0.005404, 0.0),
    2: (-1499.5, -0.012681, 0.020121, -0.0036133),
    4: (-0.042426, 0.016427, -0.0058708, 0.0),
    5: (0.0, -0.017116, -0.0079778, -0.0024473),
    6: (-0.85133, 0.19064, -0.0003902, -0.0015761),
    7: (-1.0134, 0.046367, 0.014527, -0.00047445),
    8: (-7.7917, 0.0043127, -0.00052307, 0.0),
    9: (-186170000000.0, 0.0089152, -0.0011493, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-8.51, 0.5, 1.5839),  # 1
    (-17.69, 0.05, None),
    (0.0, 0.05, None),
    (2.37, 1.17, 1.5256),
    (-6.34, 1.27, None),  # 5
    (-0.62, 0.5, 1.5839),
    (-1.06, 0.05, None),
    (2.58, 1.77, 1.5256),
    (74.34, 1.65, None),  # 9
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
