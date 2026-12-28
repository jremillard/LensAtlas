"""US6744570B1/library-a: four-element aspheric taking lens, f/4. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from scipy.optimize import brentq

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
FIELDS = (0.0, 20.0, 30.0)
F_NUMBER = 4.0
STOP = 3
START = 2.0  # object plane in front of the first vertex for the traced rays
IMAGE_HEIGHT = 4.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number), then K and A4 to A10
    (3.548, 1.161, (1.58913, 61.28), -0.22437, 2.5359e-03, 4.2096e-04, 1.2178e-05, 8.8312e-06),
    (16.802, 0.593, (), 15, 6.0134e-03, -1.2266e-03, 5.8101e-04, -1.1992e-04),
    (0.0, 1.343, ()),  # stop
    (-3.817, 1.377, (1.53048, 55.72), 1, -2.3442e-02, -7.8672e-03, 7.5751e-03, -3.5641e-04),
    (-1.576, 0.447, (), -0.73308, -3.8537e-03, 6.4572e-04, -2.0007e-04, 4.8166e-04),
    (-2.73, 1.686, (1.5834, 30.23), -0.980356, -2.0508e-02, 5.8512e-03, -4.3953e-05, -1.12e-04),
    (-4.28, 0.1, ()),
    (-5.779, 0.833, (1.53048, 55.72)),
    (5.219, 0.5, (), -3.4561, -1.4117e-02, 6.5211e-04, -1.1832e-05, -5.6001e-07),
    (0.0, 0.7, (1.5168, 64.2)),
    (0.0, 0.5437663997, ()),
]  # fmt: skip


def build(rows, object_distance, epd, stop=STOP):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=max(FIELDS), flds=list(FIELDS))
    osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
    sm.do_apertures = False
    sm.gaps[0].thi = object_distance
    for number, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *glass])
        if number == stop:
            sm.set_stop()
        if shape:
            conic, *terms = shape
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(first, last):
    """Surfaces first to last in air."""
    opm = build(ROWS[first - 1 : last], 1e10, 0.1, stop=1)
    return opm["analysis_results"]["parax_data"].fod.efl


focal = focal_length(1, len(ROWS))
epd = focal / F_NUMBER
parax = build(ROWS, 1e10, epd)["analysis_results"]["parax_data"]
fod = parax.fod
lens = build(ROWS, START, epd)["seq_model"]


def field(angle):
    """Direction and paraxial entrance pupil centre on the start plane, angle in radians."""
    direction = np.array([0.0, math.sin(angle), math.cos(angle)])
    return direction, -math.tan(angle) * (fod.enp_dist + START)


def chief_height(angle):
    """Real chief ray, aimed at the stop centre."""
    direction, y = field(angle)
    for _ in range(30):
        ray = trace.trace(lens, np.array([0.0, y, 0.0]), direction, WAVELENGTHS[1])[0]
        miss = ray[STOP][0][1]
        if abs(miss) < 1e-10:
            return abs(float(ray[-1][0][1]))
        moved = trace.trace(lens, np.array([0.0, y + 1e-7, 0.0]), direction, WAVELENGTHS[1])[0]
        y -= miss * 1e-7 / (moved[STOP][0][1] - miss)
    raise RuntimeError("chief ray not aimed")


guess = math.atan(IMAGE_HEIGHT / focal)
angle = brentq(lambda a: chief_height(a) - IMAGE_HEIGHT, 0.9 * guess, 1.05 * guess)

scale = chief_height(1e-3) / math.tan(1e-3)  # height of a small angle, in the image plane
print(
    json.dumps(
        {
            "f": focal,
            "f_f1": focal / focal_length(1, 2),
            "f_fr": focal / focal_length(4, 9),  # rear lens unit: lenses 2 to 4
            "t4_f": ROWS[7][1] / focal,
            "f_f3": abs(focal / focal_length(6, 7)),
            "dist": 100 * (IMAGE_HEIGHT / (scale * math.tan(angle)) - 1),
        }
    )
)
