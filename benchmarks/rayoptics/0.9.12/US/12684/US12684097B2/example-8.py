"""Wide projection lens with intermediate picture. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.4147464, 0.0017777123, 3.4490917e-05, -5.7611777e-06, 7.4469629e-08, 6.9449899e-09, -1.8788527e-10, -4.7343381e-12, 2.1007545e-13, 1.180651e-15, -1.2612907e-16, 4.0913794e-19, 4.2466115e-20, -3.6926214e-22, -7.2924829e-24, 9.9248707e-26, 3.6258054e-28, -9.7954146e-30, 3.5143489e-32),
    2: (-4.7456972, 0.0022970637, -0.00021589344, 2.5069755e-05, -1.9149384e-06, 7.5922331e-08, -1.0050961e-09, -3.5690958e-11, 1.9192048e-12, -4.3775005e-14, 5.0812505e-16, 1.1536497e-17, -5.7556132e-19, -7.6932714e-21, 1.0326221e-21, -2.913766e-23, 3.8904933e-25, -2.4240685e-27, 4.8205067e-30),
    19: (-4.6768238, 0.0, 1.4529358e-05, -1.7067007e-06, 3.3371827e-07, -7.863884e-08, 5.7489108e-09, 3.0904551e-10, -6.6839017e-11, 1.8485907e-12, 2.2650344e-13, -1.4655056e-14, -2.1927976e-16, 3.751369e-17, -3.4506329e-19, -4.301249e-20, 8.7489505e-22, 1.87928e-23, -5.0716397e-25),
    20: (-0.16643871, 6.6844047e-20, 3.9572407e-05, -2.7759897e-06, 2.6229316e-07, -9.1085322e-09, -2.747125e-09, 2.6181497e-10, 5.9358552e-12, -1.4425797e-12, 1.4159813e-14, 3.8853705e-15, -9.1923691e-17, -5.7396637e-18, 1.8320345e-19, 4.4636184e-21, -1.6948724e-22, -1.4300797e-24, 6.1646451e-26),
    23: (0.3387039, -1.0534808e-19, 1.7130621e-06, 9.9002376e-07, -2.6304305e-08, -1.3124718e-08, 1.9021557e-09, -3.894933e-12, -1.2130022e-11, 2.9253005e-13, 3.8895228e-14, -1.0531538e-15, -8.0150813e-17, 1.6620655e-18, 1.1172026e-19, -1.2481771e-21, -9.5365218e-23, 3.6105081e-25, 3.6418672e-26),
    24: (-0.13885279, 0.0, -1.0359266e-06, 1.7637691e-06, -1.0057597e-08, -4.4981235e-08, 5.6080916e-09, 3.4140701e-11, -4.6226213e-11, 1.9385332e-12, 1.348193e-13, -1.088232e-14, -8.5962232e-17, 2.5042193e-17, -3.1938916e-19, -2.6734491e-20, 6.3939451e-22, 1.0847508e-23, -3.451208e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-13.5866, 3.499, 1.53158),  # 1
    (-24.2661, 9.5616, None),
    (63.4433, 1.7003, 1.8042),
    (20.4061, 7.3956, None),
    (96.6959, 1.2003, 1.8042),  # 5
    (16.9432, 18.5218, None),
    (-26.0435, 10.7823, 1.58913),
    (-50.7306, 2.2391, None),
    (139.7282, 8.5672, 1.48749),
    (-33.9915, 11.885, None),  # 10
    (50.4244, 2.6337, 1.71736),
    (152.6116, 41.5009, None),
    (48.6419, 12.3541, 1.58913),
    (-28.9712, 1.32, 1.84667),
    (0.0, 1.1566, None),  # 15
    (116.2197, 1.4, 1.84667),
    (30.4357, 14.7154, 1.497),
    (-42.1254, 0.7584, None),
    (-47.5687, 4.2813, 1.51007),
    (-28.6725, 55.8683, None),  # 20
    (112.1696, 7.9514, 1.80518),
    (-112.1696, 44.9307, None),
    (-28.5698, 3.8037, 1.51007),
    (-27.1054, 19.7283, None),
    (127.928, 6.8025, 1.7725),  # 25
    (-25.9831, 1.12, 1.80518),
    (-52.1136, 12.2331, None),
    (0.0, 3.3532, None),
    (-22.6459, 1.0119, 1.80518),
    (51.5901, 0.3488, None),  # 30
    (77.2783, 4.5422, 1.53172),
    (-32.7095, 11.9033, None),
    (-281.9466, 9.0196, 1.48749),
    (-27.3764, 1.3994, None),
    (40.0006, 4.8565, 1.80518),  # 35
    (11227.2406, 0.5693, None),
    (-345.0975, 1.1367, 1.8044),
    (12596.3176, 16.7007, None),
    (0.0, 26.9, 1.5168),
    (0.0, 0.0375, None),  # 40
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
out["image"] = focus(lens)
print(json.dumps(out))
