"""Catadioptric lithography lens for 193 nm, 4 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 42
EPD = 1.0  # no value depends on it
DISTANCE = 36.439  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-235.081, 57.193, 1.56019),  # 1
    (-296.984, 0.114, None),
    (980.895, 57.193, 1.56019),
    (-404.213, 256.367, None),
    (-44202.409, 46.898, 1.56019),  # 5
    (304.521, 119.76, None),
    (565.855, 57.193, 1.50138),
    (-441.237, 46.855, None),
    (403.722, 14.231, 1.56019),
    (168.569, 0.355, None),  # 10
    (169.26, 41.945, 1.50138),
    (297.659, 360.559, None),
    (-288.956, 17.618, 1.56019),
    (-1362.463, 11.696, None),
    (-379.633, -11.696, "mirror"),  # 15
    (-1362.463, -17.618, 1.56019),
    (-288.956, -360.559, None),
    (297.659, -41.945, 1.50138),
    (169.26, -0.355, None),
    (168.569, -14.231, 1.56019),  # 20
    (403.722, -46.855, None),
    (-441.237, -57.193, 1.50138),
    (565.855, -155.501, None),
    (-390.727, -29.649, 1.56019),
    (-216.684, -14.478, None),  # 25
    (-483.472, -40.264, 1.50138),
    (373.018, -14.083, None),
    (212.5, -18.668, 1.56019),
    (-752.41, -11.954, None),
    (-447.892, -57.193, 1.50138),  # 30
    (305.822, -333.558, None),
    (-2215.659, -29.691, 1.56019),
    (-355.135, -21.084, None),
    (-397.251, -47.749, 1.50138),
    (917.284, -0.06, None),  # 35
    (-585.1, -29.886, 1.56019),
    (-416.841, -29.423, None),
    (-700.44, -33.483, 1.50138),
    (3715.651, -0.06, None),
    (-436.109, -43.924, 1.50138),  # 40
    (-1705.824, -177.385, None),
    (0.0, -154.23, None),
    (-355.478, -49.014, 1.56019),
    (563.952, -4.328, None),
    (395.497, -25.883, 1.56019),  # 45
    (682.185, -0.392, None),
    (-587.031, -34.883, 1.56019),
    (-20495.28, -0.281, None),
    (-119.424, -53.761, 1.50138),
    (-94.335, -4.064, None),  # 50
    (-104.283, -20.589, 1.56019),
    (-88.144, -9.801, None),
    (-86.532, -33.024, 1.50138),
    (-102.692, -1.79, None),
    (-146.044, -17.14, 1.56019),  # 55
    (-173.63, -1.467, None),
    (-152.784, -23.238, 1.56019),
    (-416.705, -1.721, None),
    (-378.175, -16.255, 1.56019),
    (-3716.296, -9.676, None),  # 60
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
