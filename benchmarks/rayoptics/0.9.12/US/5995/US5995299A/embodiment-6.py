"""Zoom lens, 7 elements, 36.68 to 87.92 mm, f/5.05 to 12.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (6.0966, 10.1195),
    2: (1.5, 45.69281),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.91468784, 0.0002498859204108, 2.53620557552e-07, 1.127943378e-07, -7.621912839e-09),
    3: (7.98101584, 1.528856127e-05, 3.062646493e-06, 2.382370894e-07, -2.957051619e-09),
    11: (1.06181303, -7.613346094e-05, -1.86410334e-06, 7.153711129e-09, -3.230579788e-12),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (8.016, 2.0, 1.48749),  # 1
        (-27.215, 0.13, None),
        (-18.236, 0.98, 1.883),
        (14.501, 1.61, None),
        (-31.638, 1.7, 1.48749),  # 5
        (-9.507, 1.52, None),
        (-171.738, 1.56, 1.5927),
        (-14.553, 0.95, None),
        (0.0, d9, None),
        (-96.901, 1.95, 1.68893),  # 10
        (-16.784, 1.9, None),
        (-11.082, 0.78, 1.883),
        (-52.602, 2.77, None),
        (-8.775, 0.8, 1.883),
        (-16.572, d15, None),  # 15
    ]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg1"] = focal_length(build(table[0:8], first=1))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
