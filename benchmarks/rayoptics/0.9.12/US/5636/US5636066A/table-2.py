"""Lithography lens for 193 nm with one concave mirror, 4 times smaller, NA 0.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 25  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 4.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (95.98, 10.0, 1.561),  # 1
    (65.75, 12.0, None),
    (1434.55, 7.0, 1.561),
    (60.07, 11.0, None),
    (-23.22, 10.0, 1.561),  # 5
    (-27.51, 0.3, None),
    (251.93, 8.0, 1.561),
    (51.85, 8.0, None),
    (-68.4, 7.0, 1.561),
    (-66.6, 51.0, None),  # 10
    (763.14, 15.0, 1.561),
    (-105.25, 2.0, None),
    (-2171.46, 11.0, 1.561),
    (-398.28, 0.6, None),
    (657.88, 15.0, 1.561),  # 15
    (-195.65, 65.0, None),
    (-1397.29, 14.0, 1.561),
    (-159.18, 8.0, None),
    (238.03, 11.0, 1.561),
    (-292.91, 0.5, None),  # 20
    (90.28, 11.2, 1.561),
    (-713.33, 4.0, None),
    (-101.29, 9.0, 1.561),
    (-216.96, 0.3, None),
    (48.77, 10.0, 1.561),  # 25
    (43.54, 5.0, None),
    (-112.55, 4.0, 1.561),
    (21.6, 1.5, None),
    (204.26, 12.0, 1.561),
    (-34.05, 0.3, None),  # 30
    (24.14, 7.5, 1.561),
    (-42.62, 140.0, None),
    (-131.63, 10.5, 1.561),
    (-280.63, 5.2, None),
    (-143.16, -5.2, "mirror"),  # 35
    (-280.63, -10.5, 1.561),
    (-131.63, -175.6, None),
    (-99.65, -8.0, 1.561),
    (-856.91, -0.5, None),
    (-34.4, -8.0, 1.561),  # 40
    (-28.44, -7.0, None),
    (-44.86, -7.5, 1.561),
    (-115.52, -5.0, None),
    (79.28, -7.0, 1.561),
    (66.11, -0.5, None),  # 45
    (-22.09, -8.0, 1.561),
    (-18.08, -11.9, None),  # 47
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
