"""Lithography lens for the mercury i line, NA 0.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.5  # nm
STOP = 42
EPD = 1.0  # no value depends on it
DISTANCE = 32.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 20.661283629, None),  # 1
    (-111.188782764, 7.5, 1.47447761),
    (1044.117026287, 5.63155753, None),
    (-6522.757198827, 28.46231641, 1.61906768),
    (-152.064070605, 0.7, None),  # 5
    (4174.66699692, 18.820233303, 1.61906768),
    (-323.399070672, 0.7, None),
    (276.085518412, 28.324664425, 1.50393369),
    (-417.240395857, 0.7, None),
    (197.537123613, 18.665436059, 1.47447761),  # 10
    (747.689679031, 0.7, None),
    (117.405251606, 8.370816389, 1.61906768),
    (88.004919252, 25.692310808, None),
    (2407.809906857, 7.5, 1.50393369),
    (112.869324513, 23.41328579, None),  # 15
    (-232.219785599, 7.5, 1.57916392),
    (200.734425625, 29.730361848, None),
    (-93.822277301, 34.992229843, 1.61906768),
    (16329.783148621, 0.7, None),
    (1496.565112315, 41.754230352, 1.50393369),  # 20
    (-133.013546131, 0.7, None),
    (-997.788220363, 25.716111377, 1.50393369),
    (-213.328508971, 0.7, None),
    (565.024020217, 22.267630949, 1.57916392),
    (-783.111728915, 0.7, None),  # 25
    (156.357415717, 40.532446738, 1.50393369),
    (-8404.755315777, 0.7, None),
    (162.727735224, 28.087985964, 1.50393369),
    (2433.769683095, 7.033622247, None),
    (-894.969351597, 9.030606766, 1.50393369),  # 30
    (91.319408938, 33.822770472, None),
    (-212.432282527, 7.5, 1.50393369),
    (124.212404197, 31.911524352, None),
    (-116.574231997, 27.624156767, 1.61906768),
    (569.538912765, 9.72888618, None),  # 35
    (-1057.564068923, 22.838848295, 1.50393369),
    (-171.030233916, 0.7, None),
    (366.961198433, 28.192949883, 1.50393369),
    (-414.260486992, 0.7, None),
    (384.366160426, 25.455343714, 1.50393369),  # 40
    (-641.891335386, -2.76611108, None),
    (0.0, 5.636846798, None),
    (431.03184548, 37.977337508, 1.50393369),
    (-228.618310317, 3.199548355, None),
    (-218.508619872, 23.845728106, 1.61906768),  # 45
    (240.366071551, 13.230649262, None),
    (522.257860819, 31.407780366, 1.50393369),
    (-311.265656291, 0.7, None),
    (246.201672686, 35.112104162, 1.50393369),
    (6270.516480178, 0.7, None),  # 50
    (155.310012192, 46.384312484, 1.50393369),
    (477.890701308, 0.7, None),
    (176.712993621, 27.62139126, 1.50393369),
    (266.563889614, 0.7, None),
    (128.812275863, 58.534298914, 1.50393369),  # 55
    (387.199528908, 7.439347123, None),
    (-329.427177242, 7.5, 1.50393369),
    (53.414291554, 0.7, None),
    (47.258242704, 19.426754985, 1.50393369),
    (-732.790228385, 1.488401667, None),  # 60
    (0.0, 2.0, 1.47447761),
    (0.0, 11.999857, None),  # 62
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
print(json.dumps(out))
