"""Phone camera lens, 4 elements, 4.65 mm, f/2.8, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.69628, -0.02078, -0.021734, 0.010103),
    5: (-1.674, 0.017428, -0.006485, 0.0),
    6: (2.2608, 0.030315, -0.0014105, 0.0),
    7: (-3.4614, -0.028465, 0.0055681, 0.0),
    8: (0.0, -0.0042958, 0.00045975, 0.0),
    9: (-6.3059, -0.013126, 0.00040147, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.8, 0.91, 1.8061),  # 1
    (14.15, 0.21, None),
    (0.0, 1.14, None),
    (-2.61, 0.95, 1.5091),
    (-2.1, 0.05, None),  # 5
    (-4.06, 1.58, 1.5091),
    (-0.88, 0.2, None),
    (0.0, 0.5, 1.5839),
    (0.91, 0.61, None),
    (0.0, 0.88, None),  # 10
    (0.0, 0.02007677, None),  # 11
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
out["image"] = focus(lens)
print(json.dumps(out))
