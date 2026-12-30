"""Projection zoom lens, 16 elements, 1 to 2.1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d11, d14, d16, d26, d30
    1: (0.513, 2.936, 0.256, 0.411, 0.021, 0.0007227688),
    2: (0.212, 1.638, 1.249, 0.166, 0.871, -0.007383578),
    3: (0.163, 0.038, 1.663, 0.166, 2.107, -0.02681158),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (0.54123, -0.00623864, 0.34273, -0.181621, -0.0203048, 0.0380876, 0.00677609, -0.00638258, -0.00298989, 0.00201084, -9.51649e-05),
    2: (-1.86615, -0.000433948, 0.269552, -0.136321, -0.0244915, 0.0123757, 0.00894411, 0.00134887, -0.00180234, -0.000785928, 0.000295652),
    17: (0.0, 0.0, -0.176829, 0.0, -0.122854, 0.0, -0.232882, 0.0, -0.100256, 0.0, 0.0),
    18: (0.0, 0.0, -0.0795212, 0.0, -0.0653347, 0.0, -0.124811, 0.0, -0.0890628, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d11, d14, d16, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (-2.323, 0.238, 1.491),  # 1
        (-2.599, 0.094, None),
        (0.0, 0.114, 1.8081),
        (4.645, 0.095, 1.618),
        (1.377, 0.734, None),  # 5
        (-2.288, 0.081, 1.497),
        (5.483, d7, None),
        (4.907, 0.376, 1.62),
        (-4.545, 0.01, None),
        (9.576, 0.195, 1.699),  # 10
        (-12.726, d11, None),
        (3.201, 0.199, 1.5955),
        (-2.959, 0.068, 1.8052),
        (-5.317, d14, None),
        (-1.962, 0.06, 1.804),  # 15
        (64.1, d16, None),
        (-2.947, 0.293, 1.5686),
        (-1.274, 0.009, None),
        (-9.729, 0.064, 1.804),
        (1.611, 0.447, 1.497),  # 20
        (-1.402, 0.039, None),
        (-1.226, 0.072, 1.8061),
        (23.886, 0.319, 1.497),
        (-2.062, 0.01, None),
        (14.472, 0.529, 1.497),  # 25
        (-1.567, d26, None),
        (6.945, 0.167, 1.8052),
        (0.0, 2.275, None),
        (0.0, 1.716, 1.5163),
        (0.0, d30, None),  # 30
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
