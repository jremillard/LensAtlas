"""Super wide angle camera lens, 7 elements, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0415, -0.0072169, 0.0010529, -7.0513e-05),
    4: (0.0, 0.078424, -0.013731, 0.011514, -0.0022907),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.361, 0.634, 1.7725),  # 1
    (2.917, 1.94, None),
    (-7.296, 1.76, 1.49176),
    (3.887, 2.204, None),
    (-15.84, 1.436, 1.84666),  # 5
    (-3.45, 0.574, None),
    (0.0, 1.338, None),
    (-29.92, 0.317, 1.84666),
    (2.549, 2.165, 1.51633),
    (-3.963, 0.035, None),  # 10
    (4.186, 0.317, 1.84666),
    (2.4, 1.76, 1.7725),
    (-8.712, 0.0, None),
    (0.0, 0.422, 1.51633),
    (0.0, 2.423, None),  # 15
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
