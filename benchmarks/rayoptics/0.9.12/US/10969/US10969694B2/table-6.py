"""Lithography lens for three lines of the mercury lamp, 4:1, NA 0.5, third example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 405.0  # nm
STOP = 35
EPD = 1.0  # no value depends on it
DISTANCE = 32.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -9.182794e-08, 6.884958e-13, -5.077849e-17, 9.302395e-22, -4.390969e-26),
    7: (0.0, -6.568947e-09, 1.277524e-13, -4.325228e-18, 2.450355e-23, 0.0),
    15: (0.0, -7.898302e-09, 1.286017e-12, -9.282742e-17, 9.513874e-21, -3.470279e-25),
    18: (0.0, -1.878843e-07, 2.50734e-12, -3.644086e-16, -3.481037e-20, 1.845741e-23),
    22: (0.0, 3.835721e-08, -1.911077e-11, 1.07686e-16, 1.486346e-19, -9.20875e-24),
    29: (0.0, -3.932202e-09, -3.235165e-13, -1.490077e-17, -6.784795e-22, -1.190848e-26),
    47: (0.0, 4.088695e-08, 3.957902e-13, -4.413959e-18, -6.329655e-22, 5.966095e-27),
    54: (0.0, -4.510637e-08, 4.931868e-13, 2.908032e-17, -3.767257e-21, 5.908545e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, 1.469595),  # 1
    (0.0, 13.722113, None),
    (-88089.103596, 24.801749, 1.569035),
    (-284.078028, 5.879845, None),
    (-324.276413, 10.0, 1.469595),  # 5
    (164.471863, 119.93098, None),
    (783.665848, 49.595673, 1.469595),
    (-261.980527, 0.5, None),
    (277.892422, 46.14439, 1.469595),
    (-933.052133, 0.999273, None),  # 10
    (235.0663, 26.913485, 1.569035),
    (567.178136, 0.999873, None),
    (161.748721, 36.593609, 1.469595),
    (1200.942967, 8.14854, None),
    (-7125.311481, 10.0, 1.469595),  # 15
    (76.630085, 40.928588, None),
    (-280.223515, 10.0, 1.469595),
    (149.972488, 16.360169, None),
    (-552.378368, 16.895913, 1.569035),
    (-171.668434, 25.426796, None),  # 20
    (-83.567201, 10.0, 1.469595),
    (159.765616, 63.525462, None),
    (-196.862683, 21.612869, 1.441484),
    (-137.24361, 10.299271, None),
    (-4519.920765, 42.539586, 1.441484),  # 25
    (-160.492434, 0.999669, None),
    (796.546575, 40.756607, 1.441484),
    (-212.848898, 0.998475, None),
    (-252.059497, 9.999214, 1.469595),
    (189.935323, 6.421712, None),  # 30
    (211.064944, 62.34008, 1.441484),
    (-179.59318, 1.96063, None),
    (-184.365402, 10.0, 1.569035),
    (-952.597178, 18.614077, None),
    (0.0, -17.61476, None),  # 35
    (415.446251, 42.947226, 1.441484),
    (-232.00909, 0.998803, None),
    (-370.771731, 10.0, 1.530196),
    (188.062339, 3.731176, None),
    (192.483627, 62.919554, 1.441484),  # 40
    (-201.054753, 0.998436, None),
    (-254.124823, 10.0, 1.530196),
    (415.051249, 0.99907, None),
    (176.480015, 49.892076, 1.441484),
    (-757.866622, 16.36491, None),  # 45
    (-274.634617, 10.0, 1.469595),
    (365.501402, 0.999335, None),
    (225.431085, 39.807869, 1.441484),
    (-985.166839, 1.106539, None),
    (248.505089, 42.056104, 1.441484),  # 50
    (-452.942535, 15.575839, None),
    (204.336719, 29.262404, 1.569035),
    (-1459.732793, 5.542878, None),
    (-1211.9073, 10.0, 1.469595),
    (79.584147, 1.996835, None),  # 55
    (77.816247, 30.059958, 1.569035),
    (226.80799, 10.677199, None),
    (-10989.163903, 57.444347, 1.469595),
    (-1890.769627, 1.999291, None),
    (0.0, 5.0, 1.469595),  # 60
    (0.0, 12.0, None),  # 61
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
