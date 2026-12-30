"""Lithography lens for the mercury i line, NA 0.75, 3 aspheric surfaces. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.5  # nm
STOP = 38
EPD = 1.0  # no value depends on it
DISTANCE = 32.0  # of the object
OBJECT_INDEX = 0.999982

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -1.56147159e-08, -1.52606461e-11, -2.08874252e-16, -3.92787668e-20, 1.72279373e-23, -5.82399558e-28),
    6: (0.0, 2.20837511e-07, 1.12020181e-11, 1.81576327e-16, 1.17156759e-19, -6.17971012e-24, -9.86320452e-28),
    21: (0.0, 3.8975856e-08, -1.1827636e-12, 6.47133946e-17, -5.50034606e-21, 3.40396458e-25, -1.66626084e-29),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.75, 0.999982),  # 1
    (257.086302851, 27.456447389, 1.50393369),
    (-209.777767013, 5.733033666, 0.999982),
    (2246.853389192, 23.793787473, 1.50393369),
    (-138.529935896, 11.758456054, 0.999982),  # 5
    (-146.562707269, 7.0, 1.50393369),
    (150.19886675, 19.695432873, 0.999982),
    (-161.550278545, 7.0, 1.50393369),
    (230.213267801, 21.66822926, 0.999982),
    (-135.020922361, 7.0, 1.50393369),  # 10
    (275.793524158, 31.866782379, 0.999982),
    (-720.783416016, 21.068987402, 1.50393369),
    (-197.724036374, 0.75, 0.999982),
    (-2932.235141013, 32.346252327, 1.50393369),
    (-202.687476756, 0.75, 0.999982),  # 15
    (556.989011171, 44.824840928, 1.50393369),
    (-261.299354979, 0.75, 0.999982),
    (168.067932476, 43.818178326, 1.50393369),
    (2212.229044278, 0.75, 0.999982),
    (154.602221691, 27.974537641, 1.50393369),  # 20
    (511.109614775, 1.427020587, 0.999982),
    (203.750042471, 10.957454904, 1.50393369),
    (97.63702278, 27.072757658, 0.999982),
    (912.104284745, 7.0, 1.57916392),
    (129.851178911, 29.850899965, 0.999982),  # 25
    (-157.865355431, 7.0, 1.57916392),
    (310.030976716, 30.535116324, 0.999982),
    (-97.189133534, 16.22540318, 1.57916392),
    (978.355427585, 11.13138268, 0.999982),
    (-465.646326964, 32.69610203, 1.50393369),  # 30
    (-175.840701401, 1.107688422, 0.999982),
    (-1255.602600202, 30.875369801, 1.50393369),
    (-206.718714998, 0.75, 0.999982),
    (625.328941866, 55.961745005, 1.50393369),
    (-195.40610712, 4.758523121, 0.999982),  # 35
    (-179.946479842, 12.0, 1.61906768),
    (-326.560052532, 6.6, 0.999982),
    (0.0, 1.0, 0.999982),
    (880.27743148, 37.59171599, 1.50393369),
    (-386.53756315, 0.75, 0.999982),  # 40
    (-387.452099603, 12.0, 1.61906768),
    (-486.582839626, 0.75, 0.999982),
    (338.819180262, 55.758188246, 1.50393369),
    (-353.67703429, 0.94212274, 0.999982),
    (-351.560711397, 12.0, 1.61906768),  # 45
    (-2553.3051338, 0.75, 0.999982),
    (278.431299377, 9.99999839, 1.61906768),
    (141.274492122, 1.449051032, 0.999982),
    (142.560885188, 56.685027449, 1.50393369),
    (4205.079723653, 0.75, 0.999982),  # 50
    (125.23990917, 24.63855939, 1.50393369),
    (211.511418953, 0.75, 0.999982),
    (129.722868649, 31.49945331, 1.50393369),
    (933.062064234, 4.174005465, 0.999982),
    (0.0, 40.807448591, 1.50393369),  # 55
    (0.0, 3.0, 0.999982),
    (0.0, 40.0, 1.50393369),
    (0.0, 10.0, 0.999982),  # 58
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
print(json.dumps(out))
