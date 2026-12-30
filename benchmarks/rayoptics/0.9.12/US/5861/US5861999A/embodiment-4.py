"""Wide-angle lens, 7 elements, 1 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.08881, -0.02711, 0.007969, -0.0006118),
    4: (0.0, 0.1172, -0.04897, 0.02556, -0.001397),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.0, 0.5, 1.7725),  # 1
    (2.016, 1.793, None),
    (-10.108, 1.149, 1.49176),
    (6.008, 1.95, None),
    (-16.636, 1.3, 1.84666),  # 5
    (-3.553, 1.88, None),
    (95.609, 0.3, 1.84666),
    (2.691, 2.0, 1.51633),
    (-3.867, 0.03, None),
    (4.862, 0.3, 1.84666),  # 10
    (2.512, 1.3, 1.7725),
    (-8.951, 0.0, None),
    (0.0, 0.422, 1.51633),
    (0.0, 2.622, None),  # 14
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[11:-1])
print(json.dumps(out))
