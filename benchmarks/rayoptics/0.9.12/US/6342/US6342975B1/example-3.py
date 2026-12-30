"""Zoom lens, 7 elements, 38.901 to 131.002 mm, f/4.43 to 11.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (0.5, 13.2658, 7.094568),
    2: (7.5068, 4.7637, 33.579434),
    3: (11.4921, 0.1659, 70.29623),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00026734, -2.9845e-06, 2.0759e-08, 9.3091e-11),
    2: (0.0, -0.00029397, -3.9853e-06, 4.513e-08, 1.238e-11),
    4: (0.0, -4.4297e-05, 1.2643e-06, 3.7315e-09, -2.7993e-10),
    8: (0.0, 0.00019748, 2.7669e-06, -2.3551e-08, 1.6178e-10),
    12: (-0.0057, 0.00010379, 1.4137e-06, -1.2929e-08, 1.2333e-10),
    13: (0.0, -1.7801e-05, 4.2294e-06, -4.5896e-08, 2.2032e-10),
    14: (0.0, -6.321e-05, 5.3959e-06, -6.0427e-08, 2.8507e-10),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (20.3746, 1.6728, 1.7725),  # 1
        (18.4586, 0.4358, None),
        (37.2888, 2.7, 1.497),
        (-37.7498, d4, None),
        (-398.5106, 0.409, 1.65412),  # 5
        (11.4046, 0.1, None),
        (9.2814, 3.9125, 1.6393),
        (25.8398, 1.0, None),
        (0.0, 3.0367, None),
        (843.7291, 1.65, 1.48749),  # 10
        (-13.4647, d11, None),
        (-10.5541, 5.1496, 1.84666),
        (-11.4487, 0.355, None),
        (-11.3599, 0.8, 1.618),
        (-76.8658, d15, None),  # 15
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
