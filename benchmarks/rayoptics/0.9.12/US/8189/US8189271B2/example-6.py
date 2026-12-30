"""Wide-angle lens, 4 elements, 0.805 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 7
EPD = 0.04  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.308746, -0.0958528, 0.00812715, -0.000642901, -0.00287343, 0.00146564, 0.000103817, -4.61403e-05, -1.20774e-05, -2.97108e-06, -1.41813e-06, 8.96607e-07, -4.65622e-08, 3.25922e-08, 3.47366e-09, -4.34125e-09, -6.3478e-10, 2.3557e-10),
    4: (-1.0, 0.758219, -0.514886, 0.243705, 0.325136, -0.115516, -0.239981, -0.0485307, 0.0734058, 0.0500071, -0.0125092, 0.00884932, -0.00632336, -0.00293247, -0.00174051, 0.00053492, 3.34232e-05, 0.000848748, -0.000318205),
    5: (-1.0, 0.371626, -0.430582, 0.400929, 0.0510653, -0.380937, 0.302342, -0.101779, 0.0368756, -0.0249782, 0.000859198, -0.00657292, 0.00406514, 0.00321901, 0.00236447, -0.00198438, 6.32528e-05, -0.000650616, 0.000315776),
    6: (-1.0, 0.0152682, 0.151791, -0.209959, 0.0454238, 0.386937, -0.420148, -0.0285916, -0.229727, 0.243908, 0.586481, -0.320594, -0.096838, -0.101737, -0.101457, -0.169356, 0.34923, 0.0939323, -0.138148),
    8: (-1.0, 0.049513, -0.851843, 1.60428, 15.0496, -105.674, 238.01, -182.366, 218.528, -58.0371, -4946.51, 12982.2, -6335.2, -2148.1, -24122.6, 30133.3, 38200.3, -75796.8, 32010.8),
    9: (-1.0, 0.127588, -1.00038, 2.97736, -3.80323, 0.901559, 1.29408, 1.29762, -1.08584, -4.86397, 5.7981, -1.25877, 0.0116777, -0.630492, -0.0392293, 0.254806, -0.0188165, 0.0380863, -0.0321156),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.9693, 1.1, 1.7762),  # 1
    (4.2634, 2.5372, None),
    (-1.5441, 1.1, 1.5334),
    (9.2453, 0.4439, None),
    (3.0626, 1.9056, 1.61965),  # 5
    (-10.8856, 0.6826, None),
    (0.0, 0.05, None),
    (65.0607, 1.5676, 1.5334),
    (-0.9742, 1.987935, None),  # 9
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
out["bf"] = focus(lens)
print(json.dumps(out))
