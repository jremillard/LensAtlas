"""Lithography lens for 351 nm, NA 0.7, one aspheric surface. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 351.1  # nm
STOP = 43
EPD = 1.0  # no value depends on it
DISTANCE = 35.024  # of the object
OBJECT_INDEX = 0.999982

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    20: (10.137327, 4.0139591e-08, 1.1813452e-13, 4.5259406e-17, -2.9594696e-21, 1.1174027e-24, -6.2923814e-29),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-908.93348, 7.0, 1.506235),  # 1
    (284.3255, 6.4165, 0.999982),
    (968.84099, 23.7611, 1.506235),
    (-212.21935, 0.7, 0.999982),
    (413.73094, 17.2081, 1.506235),  # 5
    (-424.88479, 18.8724, 0.999982),
    (591.81336, 19.7102, 1.506235),
    (-250.67222, 0.7, 0.999982),
    (-2772.23751, 12.8582, 1.506235),
    (-255.60433, 0.7, 0.999982),  # 10
    (4699.63023, 9.0382, 1.506235),
    (120.65688, 26.0302, 0.999982),
    (-182.28783, 6.0, 1.506235),
    (302.39827, 20.1533, 0.999982),
    (-140.55154, 6.0, 1.506235),  # 15
    (205.78996, 0.7, 0.999982),
    (197.09815, 10.0, 1.506235),
    (223.79756, 27.0961, 0.999982),
    (-191.72586, 8.0, 1.506235),
    (-343.08973, 2.2458, 0.999982),  # 20
    (-292.95078, 19.3593, 1.506235),
    (-143.32621, 0.7, 0.999982),
    (1440.49435, 47.0689, 1.506235),
    (-155.30867, 0.7, 0.999982),
    (-2647.76343, 13.832, 1.506235),  # 25
    (-483.82832, 0.7, 0.999982),
    (169.6276, 45.9417, 1.506235),
    (-1090.68864, 3.2649, 0.999982),
    (102.0779, 10.0, 1.506235),
    (100.3816, 40.1873, 0.999982),  # 30
    (-504.79995, 6.0, 1.506235),
    (130.61081, 34.6867, 0.999982),
    (-153.51955, 6.0, 1.506235),
    (284.44035, 34.2788, 0.999982),
    (-114.12583, 8.2925, 1.506235),  # 35
    (731.33965, 20.4412, 0.999982),
    (-291.19603, 24.2439, 1.506235),
    (-173.68634, 0.7, 0.999982),
    (-10453.06716, 28.2387, 1.506235),
    (-304.21017, 0.7, 0.999982),  # 40
    (-2954.65846, 30.7877, 1.506235),
    (-312.0366, 7.0, 0.999982),
    (0.0, 0.0, 0.999982),
    (1325.30512, 52.2352, 1.506235),
    (-282.76663, 0.7, 0.999982),  # 45
    (276.9651, 52.6385, 1.506235),
    (-1179.05517, 25.2703, 0.999982),
    (-311.05526, 10.0, 1.506235),
    (-587.25843, 10.5026, 0.999982),
    (-374.19522, 15.0, 1.506235),  # 50
    (-293.45628, 0.7, 0.999982),
    (198.19004, 29.6167, 1.506235),
    (535.50347, 0.7, 0.999982),
    (132.82366, 34.0368, 1.506235),
    (361.69797, 12.8838, 0.999982),  # 55
    (7006.77771, 9.7505, 1.506235),
    (349.77435, 1.0142, 0.999982),
    (174.38688, 38.8434, 1.506235),
    (55.37159, 4.9107, 0.999982),
    (55.08813, 42.8799, 1.506235),  # 60
    (807.41351, 1.9795, 0.999982),
    (0.0, 3.0, 1.506235),
    (0.0, 12.0, 0.999982),  # 63
]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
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


out = {}
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
