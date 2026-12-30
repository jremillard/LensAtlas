"""Remote focusing system of a laser scanning microscope, optical system 20a. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 1040.0  # nm
STOP = 34
EPD = 0.52  # no value depends on it

POSITIONS = {  # object distance, d67
    1: (0.59371, 0.0),
    2: (0.3, 0.3),
    3: (-0.00643, 0.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    33: (-1.0, 1.1581e-07, 3.5293e-10, -3.2466e-12, 4.4282e-15),
    35: (-1.0, -9.3e-07, 2.6036e-09, 7.9816e-12, -3.0799e-14),
}  # fmt: skip


def rows(d67):
    """Surfaces 1 to 67: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.17, 1.51226),  # 1
        (0.0, 1.7293, 1.32576),
        (0.0, 1.15, 1.44999),
        (-5.9903, 5.7088, 1.75484),
        (-6.8605, 0.477, None),  # 5
        (-36.5263, 3.6, 1.5601),
        (-13.6341, 1.1825, None),
        (24.2042, 4.0, 1.48987),
        (126.6562, 1.9, 1.65413),
        (15.1716, 9.0, 1.43328),  # 10
        (-17.894, 0.5919, None),
        (43.9925, 1.9, 1.65413),
        (13.7154, 9.6635, 1.43327),
        (-12.6287, 1.9, 1.7247),
        (-21.88, 0.27, None),  # 15
        (10.9415, 10.0246, 1.48987),
        (35.2043, 2.1621, 1.7247),
        (6.0773, 5.7728, None),
        (-8.0008, 2.2, 1.59791),
        (-15.3052, 8.2967, None),  # 20
        (-18.6412, 2.8, 1.65413),
        (-12.2826, 6.3468, None),
        (0.0, 25.7068, None),
        (66.147, 4.77, 1.47883),
        (-169.4502, 3.87, None),  # 25
        (-173.9463, 3.6, 1.47883),
        (52.2924, 96.8048, None),
        (113.8974, 8.7, 1.43328),
        (-323.0818, 0.75, None),
        (137.4291, 5.55, 1.7247),  # 30
        (68.4825, 0.036, 1.5505),
        (68.4825, 15.12, 1.43328),
        (-601.1548, 114.9186, None),
        (0.0, 114.9186, None),
        (-107.5946, 15.12, 1.43328),  # 35
        (-98.5392, 0.036, 1.5505),
        (-98.5392, 5.55, 1.7247),
        (-222.5445, 0.75, None),
        (-49100.0, 8.7, 1.43328),
        (-60.4406, 96.8048, None),  # 40
        (-47.2068, 3.6, 1.47883),
        (-80.0574, 3.87, None),
        (125.7687, 4.77, 1.47883),
        (-158.8255, 30.8636, None),
        (0.0, 6.3468, None),  # 45
        (12.2826, 2.8, 1.65413),
        (18.6412, 8.2967, None),
        (15.3052, 2.2, 1.59791),
        (8.0008, 5.7728, None),
        (-6.0773, 2.1621, 1.7247),  # 50
        (-35.2043, 10.0246, 1.48987),
        (-10.9415, 0.27, None),
        (21.88, 1.9, 1.7247),
        (12.6287, 9.6635, 1.43327),
        (-13.7154, 1.9, 1.65413),  # 55
        (-43.9925, 0.5919, None),
        (17.894, 9.0, 1.43328),
        (-15.1716, 1.9, 1.65413),
        (-126.6562, 4.0, 1.48987),
        (-24.2042, 1.1825, None),  # 60
        (13.6341, 3.6, 1.5601),
        (36.5263, 0.477, None),
        (6.8605, 5.7088, 1.75484),
        (5.9903, 1.15, 1.44999),
        (0.0, 1.7293, 1.32576),  # 65
        (0.0, 0.17, 1.51226),
        (0.0, d67, 1.34855),  # 67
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


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
