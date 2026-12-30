"""US6008884A, example 4: lens for printing chips with ultraviolet light, NA 0.75. RayOptics 0.9.12.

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
    3: (0.965373, 4.69769e-09, -1.90197e-13, 1.12631e-17, -3.55099e-21, 7.09289e-25, -9.16514e-29, 5.86833e-33),
    16: (-2.033092, -1.53014e-09, -5.74525e-13, -1.70686e-17, 6.50293e-22, 0.0, 0.0, 0.0),
    30: (-0.023006, -1.04624e-11, 1.52933e-15, 5.81088e-19, -5.50392e-23, 1.24756e-27, 0.0, 0.0),
    34: (0.135728, -7.15391e-09, -6.07874e-13, -3.50272e-17, 2.34373e-22, 0.0, 0.0, 0.0),
    39: (2.262632, -1.1208e-09, 6.86428e-15, -1.4314e-18, 1.12838e-22, -7.14641e-28, -2.08714e-31, 7.05742e-36),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-468.68095, 18.0, 1.50839),  # 1
    (252.77895, 3.23364, None),
    (298.24991, 25.839827, 1.50839),
    (-360.06032, 0.5, None),
    (417.93565, 22.562122, 1.50839),  # 5
    (-441.51797, 0.5, None),
    (263.82049, 22.126107, 1.50839),
    (-1375.42189, 0.5, None),
    (198.61141, 29.172376, 1.50839),
    (125.13733, 17.59336, None),  # 10
    (416.27288, 13.0, 1.50839),
    (154.18091, 19.2381, None),
    (-668.9202, 13.0, 1.50839),
    (199.41335, 21.813538, None),
    (-256.36164, 13.0, 1.50839),  # 15
    (444.9615, 31.095384, None),
    (-130.5922, 13.0, 1.50839),
    (-921.24542, 12.38014, None),
    (-411.14738, 25.38458, 1.50839),
    (-189.32775, 1.174238, None),  # 20
    (-1445.99115, 33.93471, 1.50839),
    (-253.88856, 0.5, None),
    (-17379.37023, 39.125426, 1.50839),
    (-300.0, 0.5, None),
    (596.09906, 39.230416, 1.50839),  # 25
    (-610.8505, 0.5, None),
    (355.24038, 38.55169, 1.50839),
    (-2079.35584, 2.303654, None),
    (207.42218, 35.035451, 1.50839),
    (673.51306, 18.3141, None),  # 30
    (1277.16954, 14.138411, 1.50839),
    (150.32702, 32.93073, None),
    (-2376.89219, 13.177083, 1.50839),
    (156.56831, 46.042396, None),
    (-155.65637, 13.177083, 1.50839),  # 35
    (-845.75387, 27.494867, None),
    (-151.25828, 20.850589, 1.50839),
    (-4346.25296, 16.782509, None),
    (-616.9934, 25.875, 1.50839),
    (-202.18912, 2.221807, None),  # 40
    (0.0, 12.65, None),
    (4310.61591, 41.857209, 1.50839),
    (-298.03165, 0.760827, None),
    (448.01359, 49.37387, 1.50839),
    (-450.13834, 18.123926, None),  # 45
    (-280.66611, 21.961806, 1.50839),
    (-400.0, 3.771463, None),
    (388.15249, 35.013919, 1.50839),
    (2500.0, 4.945986, None),
    (274.68742, 35.755123, 1.50839),  # 50
    (1268.22336, 0.5, None),
    (161.0, 35.804931, 1.50839),
    (325.39957, 0.5, None),
    (144.80153, 30.033841, 1.50839),
    (293.86133, 9.204704, None),  # 55
    (550.0, 13.0, 1.50839),
    (89.5223, 26.819022, None),
    (87.53044, 61.711363, 1.50839),
    (495.57398, 14.412672, None),  # 59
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
