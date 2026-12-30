"""Lithography lens for 248 nm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 41
EPD = 1.0  # no value depends on it
DISTANCE = 92.999153  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (487.09105, 15.892489, 1.508379),  # 1
    (301.00614, 7.897242, None),
    (486.79059, 21.805761, 1.508379),
    (-368.41049, 1.298876, None),
    (340.1505, 21.562899, 1.508379),  # 5
    (-606.00292, 1.333304, None),
    (287.07548, 21.350347, 1.508379),
    (0.0, 2.883904, None),
    (225.35169, 20.352133, 1.508379),
    (-1279.78956, 0.5, None),  # 10
    (0.0, 12.5, 1.508379),
    (83.69915, 19.563556, None),
    (-581.88932, 11.0, 1.508379),
    (119.62709, 20.626759, None),
    (-138.0834, 12.5, 1.508379),  # 15
    (0.0, 20.147075, None),
    (-189.97235, 12.5, 1.508379),
    (0.0, 5.756002, None),
    (-448.27193, 19.796294, 1.508379),
    (-185.83886, 0.500391, None),  # 20
    (1188.90184, 27.652354, 1.508379),
    (-245.34693, 0.513616, None),
    (541.85415, 30.699496, 1.508379),
    (-308.13518, 0.5, None),
    (1603.53579, 18.590243, 1.508379),  # 25
    (-647.5166, 0.5, None),
    (319.9095, 21.850221, 1.508379),
    (0.0, 0.5, None),
    (189.11116, 29.678177, 1.508379),
    (-1305.76416, 0.5, None),  # 30
    (0.0, 15.0, 1.508379),
    (284.58304, 8.252965, None),
    (0.0, 12.5, 1.508379),
    (132.54704, 23.813045, None),
    (-181.48826, 12.5, 1.508379),  # 35
    (185.73563, 27.365292, None),
    (-120.28443, 12.5, 1.508379),
    (0.0, 16.948283, None),
    (-289.66928, 19.62677, 1.508379),
    (-167.05438, 18.247935, None),  # 40
    (0.0, 16.746374, None),
    (-2544.99909, 25.778251, 1.508379),
    (-275.55398, 0.500101, None),
    (2620.83004, 37.0, 1.508379),
    (-259.57582, 0.5, None),  # 45
    (356.94647, 18.0, 1.508379),
    (225.51496, 9.132565, None),
    (325.19248, 37.859082, 1.508379),
    (-484.35641, 0.5, None),
    (146.81336, 42.495143, 1.508379),  # 50
    (551.59386, 0.5, None),
    (119.86933, 26.207416, 1.508379),
    (172.25963, 0.5, None),
    (129.87879, 18.002139, 1.508379),
    (144.60889, 18.080609, None),  # 55
    (387.53161, 12.859402, 1.508379),
    (64.84873, 12.234875, None),
    (124.95076, 22.804725, 1.508379),
    (-908.62073, 5.111518, None),
    (0.0, 10.0, 1.508379),  # 60
    (73.53635, 0.5, None),
    (52.54759, 27.183222, 1.508379),
    (0.0, 16.999911, None),  # 63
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
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
