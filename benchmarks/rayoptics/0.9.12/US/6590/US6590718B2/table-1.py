"""Lithography lens for a mirror reticle, with a beam splitter and a concave mirror, 193 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.3  # nm
STOP = 70  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 35.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (0.0, 10.0, 1.5603261),
    (-356.062, 157.474, None),
    (452.317, 20.0, 1.5603261),
    (-207.509, 15.494, None),  # 5
    (0.0, 46.0, 1.5603261),
    (0.0, -46.0, "mirror"),
    (0.0, -11.45, None),
    (714.294, -10.0, 1.5603261),
    (-233.153, -14.054, None),  # 10
    (11257.823, -7.32, 1.5603261),
    (5681.927, -0.268, None),
    (-294.458, -29.996, 1.5603261),
    (2624.912, -21.086, None),
    (118.55, -6.001, 1.5603261),  # 15
    (372.661, -9.646, None),
    (89.532, -6.0, 1.5603261),
    (220.679, -3.804, None),
    (134.415, 3.804, "mirror"),
    (220.679, 6.0, 1.5603261),  # 20
    (89.532, 9.646, None),
    (372.661, 6.001, 1.5603261),
    (118.55, 21.086, None),
    (2624.912, 29.996, 1.5603261),
    (-294.458, 0.268, None),  # 25
    (5681.927, 7.32, 1.5603261),
    (11257.823, 14.054, None),
    (-233.153, 10.0, 1.5603261),
    (714.294, 11.45, None),
    (0.0, 46.0, 1.5603261),  # 30
    (0.0, 46.0, 1.5603261),
    (0.0, 0.0, None),
    (0.0, 11.0, None),
    (-6197.721, 20.0, 1.5603261),
    (-220.469, 289.683, None),  # 35
    (0.0, -35.0, "mirror"),
    (-283.115, -27.145, 1.5603261),
    (291.549, -0.1, None),
    (-169.09, -12.856, 1.5603261),
    (-2565.582, -24.512, None),  # 40
    (380.926, -6.0, 1.5603261),
    (3955.807, -18.476, None),
    (360.725, -6.0, 1.5603261),
    (890.059, -2.724, None),
    (-179.574, -11.56, 1.5603261),  # 45
    (-339.907, -16.696, None),
    (-147.863, -16.313, 1.5603261),
    (-65.738, -18.352, None),
    (103.683, -7.718, 1.5603261),
    (197.447, -2.785, None),  # 50
    (111.947, -15.0, 1.5603261),
    (106.337, -38.908, None),
    (-152.812, -22.411, 1.5603261),
    (194.07, -0.375, None),
    (-199.667, -7.318, 1.5603261),  # 55
    (-93.343, -30.485, None),
    (89.838, -7.125, 1.5603261),
    (197.82, -35.859, None),
    (-713.001, -13.228, 1.5603261),
    (274.158, -0.375, None),  # 60
    (-106.26, -6.375, 1.5603261),
    (-76.991, -18.206, None),
    (-207.243, -16.125, 1.5603261),
    (265.977, -0.375, None),
    (-105.982, -6.938, 1.5603261),  # 65
    (-70.15, -5.07, None),
    (-110.355, -11.25, 1.5603261),
    (-337.355, -1.5, None),
    (0.0, 0.0, None),
    (-83.054, -13.5, 1.5603261),  # 70
    (-64.019, -0.1, None),
    (-60.89, -13.5, 1.5603261),
    (-102.44, -0.101, None),
    (-65.466, -8.393, 1.5603261),
    (-75.287, -0.523, None),  # 75
    (-74.115, -10.249, 1.5603261),
    (-48.411, -4.972, None),
    (-70.661, -26.25, 1.5603261),
    (135.365, -0.038, None),
    (-38.281, -23.828, 1.5014548),  # 80
    (-41.066, -0.038, None),
    (-46.927, -9.292, 1.5014548),
    (187.5, -5.625, None),  # 83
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


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
