"""US6008884A, example 6: lens for printing chips with ultraviolet light, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 60.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    34: (0.022695, -1.27712e-08, -9.86372e-13, 1.60059e-17, 1.43506e-21, 0.0, 0.0, 0.0),
    37: (-6.954337, 1.7668e-10, 5.44891e-14, 1.10204e-18, 1.58373e-22, -2.49194e-27, 1.6687e-31, -2.94689e-37),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-420.30684, 18.0, 1.50839),  # 1
    (304.38947, 4.844904, None),
    (409.93724, 25.0, 1.50839),
    (-345.79137, 0.5, None),
    (344.48673, 24.0, 1.50839),  # 5
    (-492.43913, 0.5, None),
    (268.47429, 22.0, 1.50839),
    (-561.19048, 0.5, None),
    (228.49034, 29.172376, 1.50839),
    (124.66129, 21.915174, None),  # 10
    (2782.29168, 13.0, 1.50839),
    (168.55342, 21.234352, None),
    (-322.47044, 13.0, 1.50839),
    (323.01386, 22.100306, None),
    (-182.3932, 13.0, 1.50839),  # 15
    (1378.53916, 26.7438, None),
    (-144.71537, 13.0, 1.50839),
    (-834.60001, 13.27996, None),
    (-543.8312, 27.401869, 1.50839),
    (-205.14464, 0.5, None),  # 20
    (-800.01554, 34.638631, 1.50839),
    (-224.70509, 0.5, None),
    (-25065.93947, 39.466543, 1.50839),
    (-301.52652, 0.5, None),
    (345.26248, 39.230416, 1.50839),  # 25
    (-2517.70773, 0.5, None),
    (314.768, 38.166279, 1.50839),
    (-17038.7503, 0.5, None),
    (200.0, 34.537615, 1.50839),
    (557.24026, 17.007263, None),  # 30
    (2180.25083, 13.025262, 1.50839),
    (123.59069, 61.421633, None),
    (-205.9873, 13.177083, 1.50839),
    (202.28713, 68.57239, None),
    (-159.41306, 24.495231, 1.50839),  # 35
    (-3005.44394, 14.667092, None),
    (-697.48612, 25.875, 1.50839),
    (-225.08993, 0.5, None),
    (0.0, 12.65, None),
    (1639.18095, 38.602593, 1.50839),  # 40
    (-334.50135, 0.5, None),
    (578.12145, 49.37387, 1.50839),
    (-367.69622, 15.341733, None),
    (-266.4572, 21.961806, 1.50839),
    (-400.63356, 0.733794, None),  # 45
    (387.43403, 35.0, 1.50839),
    (2408.33297, 0.5, None),
    (250.43557, 35.0, 1.50839),
    (806.4295, 0.5, None),
    (175.0, 35.921145, 1.50839),  # 50
    (377.77144, 1.715742, None),
    (146.02491, 30.182778, 1.50839),
    (302.71543, 10.356697, None),
    (550.0, 13.0, 1.50839),
    (88.62882, 21.641507, None),  # 55
    (89.87518, 67.897884, 1.50839),
    (610.57068, 12.64727, None),  # 57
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
