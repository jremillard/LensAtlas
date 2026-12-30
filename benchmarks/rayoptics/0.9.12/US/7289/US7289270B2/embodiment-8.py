"""Wide-angle projection lens with room for a mirror, 82.6 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15
    1: (-1.074, 0.03439, 0.0084644, -0.0013923, -0.0030186, 0.00045837, 0.00038366, -8.3457e-06, -3.5247e-05, -3.3e-06, 2.657e-06, -5.1782e-08, -1.8413e-09, -3.153e-09),
    2: (-0.4224, 0.047686, 0.0063149, -0.0018709, -0.0020364, -4.5283e-05, 0.00017039, 2.0729e-05, 1.556e-05, 6.2209e-06, -9.5622e-06, -1.3157e-08, -1.7128e-08, 2.7996e-08),
    10: (0.0, 0.0, 0.088685, -0.20505, 0.34835, -0.27262, 0.02452, 0.025554, -0.0057864, 0.003695, 0.0033163, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, 0.092105, 0.055769, -0.29197, 0.42901, -0.16764, -0.14366, -0.0069608, 0.082864, 0.0013655, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.7739, 0.6104, 1.491),  # 1
    (3.3759, 1.7201, None),
    (-13.8388, 0.1554, 1.62041),
    (1.8475, 4.1127, None),
    (6.5722, 0.5732, 1.7432),  # 5
    (-8.2096, 1.8311, None),
    (0.0, 0.948, None),
    (0.0, 0.4217, None),
    (0.0, 0.6765, None),
    (1.4413, 0.2775, 1.491),  # 10
    (1.5308, 0.5234, None),
    (39.6744, 0.0999, 1.8061),
    (1.4611, 0.7807, 1.58913),
    (-10.738, 0.0555, None),
    (3.4209, 1.0082, 1.51633),  # 15
    (-2.4087, 0.8124, None),
    (0.0, 2.3194, 1.51633),
    (0.0, 0.0, None),  # 18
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
out["image"] = focus(lens)
print(json.dumps(out))
