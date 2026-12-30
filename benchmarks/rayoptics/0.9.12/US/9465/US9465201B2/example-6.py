"""Camera lens, 6 elements, 7.809 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.39  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (1.0255698, -0.00057707198, 0.00087259295, -0.00039327762, -0.00069499378, 0.0008538962, -0.00039181367, 8.2855165e-05, -6.7870781e-06),
    4: (-11.0, -0.0018070847, 0.0023699887, -0.0010103365, -0.00071087748, 0.0010448722, -0.00051383748, 0.00011685276, -1.0341914e-05),
    8: (7.699307, -0.0011580231, 0.0022054103, -0.00043144869, -0.00045776063, 0.00060752645, -0.00028674919, 6.224201e-05, -5.1590616e-06),
    9: (-0.5569126, -0.00090741481, 0.0018533671, -6.9434971e-05, -0.0013531227, 0.001251609, -0.00048083763, 8.7121617e-05, -6.058748e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.927, 1.61, 1.58913),  # 1
    (4.7883, 2.34, None),
    (7.2369, 2.5, 1.8506),
    (-84.6258, 1.49, None),
    (0.0, 1.45, None),  # 5
    (-4.6362, 0.7, 2.154),
    (-26.2712, 0.8, None),
    (47.6868, 2.14, 1.77377),
    (-6.1531, 0.22, None),
    (8.0598, 2.43, 1.883),  # 10
    (-31.7104, 1.3, None),
    (-7.2656, 0.9, 1.71736),
    (-1231.3327, 3.51, None),  # 13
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
