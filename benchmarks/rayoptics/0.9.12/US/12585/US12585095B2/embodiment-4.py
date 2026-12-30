"""Small fast projection lens f/1.1, 4.6 mm, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.5946, -0.001373, 0.003537, -0.001782, 0.0004467, -4.763e-05, 0.0),
    2: (-5.0, -0.005138, 0.0005113, -0.001237, 0.0002329, -1.36e-05, 0.0),
    3: (-0.8897, 0.06499, -0.01784, 0.02458, -0.008543, 0.0009564, 0.0),
    4: (-2.731, -0.06416, 0.02879, 0.002784, -0.0002896, -0.000375, 6.652e-05),
    5: (0.6575, -0.02162, 0.005317, -0.001955, 0.0004556, -0.0001065, 1.205e-05),
    6: (-5.005, -0.03582, 0.008991, -0.002436, 0.0004038, -4.095e-05, 1.853e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.681, 1.986, 1.545),  # 1
    (31.18, 1.156, None),
    (-1.082, 0.392, 1.636),
    (-1.182, 0.065, None),
    (5.868, 1.733, 1.636),  # 5
    (8.309, 0.771, None),
    (0.0, 0.7, 1.516),
    (0.0, 0.2, None),  # 8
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
