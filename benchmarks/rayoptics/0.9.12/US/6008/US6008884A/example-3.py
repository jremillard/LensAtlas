"""US6008884A, example 3: lens for printing chips with ultraviolet light, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 41
EPD = 1.0  # no value depends on it
DISTANCE = 60.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.651961, 2.88809e-09, -1.42241e-13, 1.38026e-17, -2.60214e-21, 1.63779e-25, 1.12908e-29, -9.64063e-34),
    16: (-2.416851, -2.03332e-09, -6.3943e-13, -1.55725e-17, -4.89171e-23, 0.0, 0.0, 0.0),
    34: (0.129246, -7.29364e-09, -5.86956e-13, -2.60844e-17, -2.84984e-22, 0.0, 0.0, 0.0),
    39: (2.269617, -1.13325e-09, 1.35572e-14, -1.15763e-18, 1.01617e-22, 1.88022e-28, -2.78178e-31, 8.71254e-36),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-444.41905, 18.0, 1.50839),  # 1
    (263.95589, 3.115278, None),
    (306.3071, 25.595388, 1.50839),
    (-353.72876, 0.5, None),
    (401.53161, 22.629592, 1.50839),  # 5
    (-458.32974, 0.5, None),
    (260.42411, 22.384483, 1.50839),
    (-1332.14165, 0.5, None),
    (201.56696, 29.172376, 1.50839),
    (123.44572, 17.498236, None),  # 10
    (391.40156, 13.0, 1.50839),
    (148.8302, 19.339575, None),
    (-756.3594, 13.0, 1.50839),
    (199.64333, 21.8833, None),
    (-251.99565, 13.0, 1.50839),  # 15
    (457.35347, 30.933422, None),
    (-130.24344, 13.0, 1.50839),
    (-920.27012, 12.350072, None),
    (-409.12942, 25.374524, 1.50839),
    (-188.90615, 1.181273, None),  # 20
    (-1424.75959, 34.047906, 1.50839),
    (-253.26753, 0.5, None),
    (-17379.22377, 39.132597, 1.50839),
    (-300.0, 0.5, None),
    (606.80606, 39.230416, 1.50839),  # 25
    (-600.0, 0.5, None),
    (354.99225, 38.635587, 1.50839),
    (-2087.99596, 2.226818, None),
    (207.60159, 35.002784, 1.50839),
    (675.59635, 18.256602, None),  # 30
    (1287.2908, 14.110578, 1.50839),
    (150.4236, 33.005885, None),
    (-2376.89219, 13.177083, 1.50839),
    (157.03647, 46.068055, None),
    (-155.91252, 13.177083, 1.50839),  # 35
    (-866.58591, 27.490041, None),
    (-153.16663, 20.801532, 1.50839),
    (-8493.66686, 16.758746, None),
    (-660.86379, 25.875, 1.50839),
    (-205.11225, 2.17687, None),  # 40
    (0.0, 12.65, None),
    (4630.94239, 41.802177, 1.50839),
    (-296.67705, 0.612232, None),
    (450.13834, 49.37387, 1.50839),
    (-448.11047, 18.090639, None),  # 45
    (-280.56579, 21.961806, 1.50839),
    (-400.0, 4.069219, None),
    (387.42237, 34.838224, 1.50839),
    (2500.0, 4.694122, None),
    (273.67184, 35.838683, 1.50839),  # 50
    (1255.46173, 0.539463, None),
    (161.0, 35.91989, 1.50839),
    (325.1163, 0.5, None),
    (144.9117, 30.06941, 1.50839),
    (293.52341, 9.245852, None),  # 55
    (550.0, 13.0, 1.50839),
    (88.42714, 26.801733, None),
    (86.53412, 61.790454, 1.50839),
    (498.55162, 14.571124, None),  # 59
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
