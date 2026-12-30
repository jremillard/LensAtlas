"""Lithography lens for 248 nm, NA 0.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 30  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 112.464  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-916.3447, 27.162, 1.5084),  # 1
    (-227.7329, 0.905, None),
    (199.0597, 36.216, 1.5084),
    (-441.339, 0.905, None),
    (403.0175, 20.824, 1.5084),  # 5
    (167.8288, 16.065, None),
    (-483.1057, 7.13, 1.5084),
    (221.4332, 28.363, None),
    (-2401.9576, 11.837, 1.5084),
    (233.007, 46.017, None),  # 10
    (-84.3358, 11.82, 1.5084),
    (579.7483, 10.191, None),
    (4476.822, 34.877, 1.5084),
    (-161.1413, 0.912, None),
    (630.733, 40.743, 1.5084),  # 15
    (-225.6397, 0.905, None),
    (525.5971, 27.516, 1.5084),
    (-583.4444, 0.905, None),
    (424.569, 22.635, 1.5084),
    (-1400.3503, 0.905, None),  # 20
    (209.4409, 33.252, 1.5084),
    (817.5253, 57.033, None),
    (-782.956, 8.601, 1.5084),
    (105.2749, 23.807, None),
    (-197.0602, 11.318, 1.5084),  # 25
    (296.259, 60.248, None),
    (-76.2987, 11.634, 1.5084),
    (2351.2231, 11.723, None),
    (-288.0927, 22.635, 1.5084),
    (-146.8438, 1.357, None),  # 30
    (-5331.1673, 40.743, 1.5084),
    (-150.1084, 0.905, None),
    (673.7285, 32.595, 1.5084),
    (-354.6255, 0.905, None),
    (261.6974, 32.429, 1.5084),  # 35
    (2282.597, 0.905, None),
    (169.2184, 28.674, 1.5084),
    (359.4642, 0.907, None),
    (111.9123, 75.365, 1.5084),
    (77.9246, 54.152, None),  # 40
    (48.6404, 18.461, 1.5084),
    (105.9265, 13.0519, None),  # 42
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
