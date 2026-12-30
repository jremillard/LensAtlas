"""Camera lens, 9 elements, 27.6 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.270572, -3.02643e-05, -1.33281e-07, -4.86336e-08, 7.53127e-10),
    13: (4.50041, -4.63832e-05, -1.90088e-07, 3.2956e-09, -2.10425e-11),
    14: (0.0859939, 7.73534e-05, -1.80446e-07, 4.46746e-09, -2.19319e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (22.258, 0.7, 1.55332),  # 1
    (7.383, 2.63, None),
    (-798.928, 1.05, 1.85478),
    (-38.938, 2.33, None),
    (-20.37, 0.6, 1.7725),  # 5
    (-33.581, 3.54, None),
    (0.0, 5.66, None),
    (28.548, 2.56, 1.51823),
    (-30.856, 3.41, None),
    (-33.879, 0.7, 1.85478),  # 10
    (71.106, 2.22, 1.497),
    (-29.956, 0.15, None),
    (34.879, 3.36, 1.55332),
    (-14.663, 1.21, None),
    (91.971, 1.04, 1.92286),  # 15
    (-698.423, 0.7, 1.6968),
    (16.49, 39.32, None),  # 17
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
