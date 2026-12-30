"""Projection lens with an image inside, 19 elements, 5.4783 mm, f/2.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24  # not given in the patent
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-2.609015543, 0.002696947412, -4.708905968e-05, -1.121916246e-05, 9.261167429e-07, -3.053132089e-08, 2.774197006e-10, 1.202808123e-11, -3.993106297e-13, 2.992348863e-15, 3.822237135e-17, -3.218919233e-21, -2.555650564e-20, 3.999924862e-22, -1.925533874e-24),
    2: (-4.853348402, 0.002048917128, -4.091996327e-05, 2.174912735e-05, -3.234642508e-06, 1.448351584e-07, 1.87033544e-09, -3.525814219e-10, 7.840963647e-12, 1.170144381e-13, -1.042716044e-15, -4.591087076e-16, 1.973231953e-17, -3.370422568e-19, 2.190856417e-21),
    5: (0.0, 0.0, -4.15836501e-05, 0.0, 6.346415846e-08, 0.0, 1.347146047e-12, 0.0, -2.568431275e-14, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    17: (-3.458468092, -0.0001403382622, -3.267332951e-08, 2.468665204e-08, -1.130537324e-08, 3.75703953e-09, -9.938343828e-10, 2.082071139e-10, -3.249612807e-11, 3.519316408e-12, -2.417779291e-13, 8.518755227e-15, 1.133185026e-17, -1.15474819e-17, 2.784988246e-19),
    18: (-32.02770705, -0.0005139901573, -0.0002785929736, 3.242704939e-06, 1.540077409e-05, -1.967755169e-06, 7.585592366e-09, 9.461359014e-09, 1.577327081e-10, -2.571173341e-11, -6.745501105e-12, 2.427729707e-13, 6.345724997e-14, -5.214576701e-15, 1.156484306e-16),
    19: (0.0, 0.0, -4.702958906e-06, 0.0, 8.925770924e-10, 0.0, -1.791411748e-12, 0.0, -2.751619281e-16, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-6.0037, 3.5994, 1.53158),  # 1
    (-9.6692, 7.5001, None),
    (96.4086, 3.5912, 1.713),
    (20.3642, 4.6558, None),
    (31.6359, 1.7991, 1.6968),  # 5
    (13.7757, 10.5318, None),
    (-50.7988, 4.0621, 1.804),
    (-42.6551, 2.4997, None),
    (-4571.9307, 2.2885, 1.804),
    (-113.2272, 19.9995, None),  # 10
    (62.9092, 5.7134, 1.497),
    (-29.0903, 0.2006, None),
    (30.4326, 8.9026, 1.603),
    (-28.169, 1.3501, 1.80518),
    (28.169, 8.0771, 1.6968),  # 15
    (-73.9394, 11.968, None),
    (-22.2911, 4.0007, 1.491),
    (-19.1034, 21.1265, None),
    (161.1602, 11.0338, 1.68893),
    (-31.6689, 22.6293, None),  # 20
    (-108.9439, 2.0099, 1.497),
    (99.737, 7.2116, 1.90366),
    (-59.4708, 33.8463, None),
    (-19.9553, 2.8799, 1.6727),
    (47.7516, 1.1154, None),  # 25
    (-651.3758, 5.0311, 1.59282),
    (-17.48, 1.099, None),
    (-14.8449, 0.9992, 1.80809),
    (-233.6406, 6.0626, 1.603),
    (-23.2241, 0.2007, None),  # 30
    (-575.5237, 8.7163, 1.59282),
    (-27.4916, 0.1996, None),
    (63.6867, 5.4945, 1.89286),
    (-260.5548, 18.5051, None),
    (0.0, 50.0, 1.51633),  # 35
    (0.0, 0.0008587711, None),  # 36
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
