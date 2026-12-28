"""US9201224B2/library-1: projector zoom lens at three positions. RayOptics 0.9.12."""

import json

import numpy as np
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from scipy.optimize import brentq

WAVELENGTH = 550.0
OBJECT = 2000.0
STOP = 5
IMAGE_HEIGHT = 11.2
POSITIONS = {1: (17.79, 27.89), 2: (10.73, 30.38), 3: (4.45, 33.26)}  # d4, d12

ASPHERES = {  # surface: K, A4 to A10
    2: (-0.3497, -4.6774e-06, -7.3181e-09, -1.6602e-11, -3.9824e-14),
    10: (7.6314, 2.5045e-05, -1.8521e-07, 8.1282e-10, -3.7046e-11),
}


def rows(d4, d12):
    """Radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (108.87, 3.5, (1.7738, 47.2)),
        (17.858, 26.84, ()),
        (40.677, 3.5, (1.9229, 20.9)),
        (49.364, d4, ()),
        (22.813, 7.14, (1.618, 63.4)),
        (87.988, 0.1, ()),
        (22.813, 7.14, (1.618, 63.4)),
        (87.988, 5.14, ()),
        (-45.11, 1.58, (1.8211, 24.1)),
        (30.13, 1.17, ()),
        (66.65, 6.63, (1.5891, 61.3)),
        (-23.658, d12, ()),
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, 0.0, ()),
    ]


def build(table, first, last, object_distance, stop):
    """Surfaces first to last."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=1.0)
    osp["fov"] = FieldSpec(osp, key=["object", "height"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = object_distance
    for number in range(first, last + 1):
        radius, thickness, glass = table[number - 1]
        sm.add_surface([radius, thickness, *glass])
        if number == stop:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(table, first, last):
    opm = build(table, first, last, 1e10, first)
    return opm["analysis_results"]["parax_data"].fod.efl


def distortion(table):
    """Chief ray through the stop centre, against the height for a very small object."""
    lens = build(table, 1, len(table), OBJECT, STOP)["seq_model"]

    def image_height(height):
        start = np.array([0.0, height, 0.0])
        t = -height / (OBJECT + 25.0)  # first guess of the slope
        for _ in range(40):
            direction = np.array([0.0, t, 1.0]) / np.hypot(1.0, t)
            ray = trace.trace(lens, start, direction, WAVELENGTH)[0]
            miss = ray[STOP][0][1]
            if abs(miss) < 1e-9:
                return abs(float(ray[-1][0][1]))
            moved = np.array([0.0, t + 1e-7, 1.0]) / np.hypot(1.0, t + 1e-7)
            miss2 = trace.trace(lens, start, moved, WAVELENGTH)[0][STOP][0][1]
            t -= miss * 1e-7 / (miss2 - miss)
        raise RuntimeError("chief ray not aimed")

    scale = image_height(1.0) / 1.0
    guess = IMAGE_HEIGHT / scale
    height = brentq(lambda h: image_height(h) - IMAGE_HEIGHT, 0.7 * guess, 1.3 * guess)
    return 100 * (IMAGE_HEIGHT / (scale * height) - 1)


out = {}
for position, spaces in POSITIONS.items():
    table = rows(*spaces)
    out[f"dist_{position}"] = distortion(table)
    if position != 2:
        out[f"f_{position}"] = focal_length(table, 1, len(table))
table = rows(*POSITIONS[1])
second = focal_length(table, 5, 12)
out["f1_f2_1"] = abs(focal_length(table, 1, 4) / second)
out["f2_f21_1"] = second / focal_length(table, 5, 8)
print(json.dumps(out))
