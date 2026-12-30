"""Lithography lens for 193 nm, NA 0.75, one aspheric surface. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.304  # nm
STOP = 44
EPD = 1.0  # no value depends on it
DISTANCE = 31.9999  # of the object
OBJECT_INDEX = 0.999982

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    21: (10.137327, 4.0139591e-08, 1.1813452e-13, 4.5259406e-17, -2.9594696e-21, 1.1174027e-24, -6.2923814e-29),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 14.6448, 0.999982),  # 1
    (-166.55059, 7.0, 1.560289),
    (506.05751, 7.6109, 0.999712),
    (2154.09731, 17.8345, 1.560289),
    (-236.44399, 0.7, 0.999712),  # 5
    (1300.07069, 17.5997, 1.560289),
    (-300.86909, 0.7, 0.999712),
    (485.10529, 18.6566, 1.560289),
    (-465.03408, 0.7, 0.999712),
    (269.9323, 21.2497, 1.560289),  # 10
    (-759.19722, 0.7, 0.999712),
    (210.59503, 26.0777, 1.560289),
    (100.59316, 23.6901, 0.999712),
    (-1723.36549, 6.3, 1.560289),
    (134.93156, 23.1342, 0.999712),  # 15
    (-253.77701, 6.3, 1.560289),
    (207.65329, 3.7881, 0.999712),
    (248.43656, 10.0, 1.560289),
    (289.02332, 27.2836, 0.999712),
    (-149.66622, 8.0, 1.560289),  # 20
    (-343.08973, 12.267, 0.999712),
    (-261.71401, 14.0893, 1.560289),
    (-158.93251, 0.7056, 0.999712),
    (2089.67024, 36.8436, 1.560289),
    (-197.66453, 0.7, 0.999712),  # 25
    (656.07716, 36.9267, 1.560289),
    (-310.68503, 15.0566, 0.999712),
    (163.06222, 40.6761, 1.560289),
    (-4111.47456, 3.5361, 0.999712),
    (250.51145, 15.0, 1.560289),  # 30
    (127.80623, 29.9608, 0.999712),
    (-395.01305, 6.3, 1.560289),
    (365.1079, 20.3664, 0.999712),
    (-193.49584, 6.3, 1.560289),
    (181.51555, 36.3017, 0.999712),  # 35
    (-117.90431, 6.3037, 1.560289),
    (1509.29994, 19.7322, 0.999712),
    (-217.57963, 13.5438, 1.560289),
    (-187.32781, 0.7, 0.999712),
    (-1458.10055, 33.4944, 1.560289),  # 40
    (-205.38045, 0.7, 0.999712),
    (975.11627, 38.4016, 1.560289),
    (-328.97948, 6.858, 0.999712),
    (0.0, 0.0, 0.999712),
    (862.1524, 33.9785, 1.560289),  # 45
    (-429.49378, 0.7, 0.999712),
    (290.91831, 39.9124, 1.560289),
    (-1135.09587, 25.2506, 0.999712),
    (-250.90293, 12.0, 1.560289),
    (-2698.09888, 15.7215, 0.999712),  # 50
    (-428.51713, 35.3166, 1.560289),
    (-229.75028, 0.7, 0.999712),
    (157.14389, 29.4847, 1.560289),
    (407.42757, 0.7, 0.999712),
    (135.439, 26.6103, 1.560289),  # 55
    (312.12527, 12.0496, 0.999712),
    (1941.44476, 12.0, 1.560289),
    (299.45406, 0.7, 0.999712),
    (134.94509, 33.4425, 1.560289),
    (56.32593, 1.3033, 0.999712),  # 60
    (53.43496, 33.3158, 1.501436),
    (353.20173, 3.0808, 0.999712),
    (0.0, 3.0, 1.560289),
    (0.0, 12.0, 0.999982),  # 64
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
