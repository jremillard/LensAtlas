"""US7558005B2/library-b: four-element aspheric imaging lens, f = 4.54. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError
from scipy.optimize import brentq

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
E = 546.074  # the printed focal lengths are for this wavelength
FIELDS = (0.0, 22.0, 32.2)
EPD = 1.54
STOP = 1
START = 2.0  # object plane in front of the first vertex for the traced rays
IMAGE_HEIGHT = 2.85

L1 = (1.69008, 53.2)
L2 = (1.632, 23.4)
L3 = L4 = (1.53318, 57.0)
FILTER = (1.5168, 64.2)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A10
    (1.51194, 0.67, L1, -0.073251, 7.73325e-03, -1.21001e-02, 3.47984e-02, -4.66565e-02),  # stop
    (5.31625, 0.15, (), 0, -3.95068e-02, -9.46271e-02, 1.7479e-02, -1.18394e-01),
    (-8.15788, 0.4, L2, 0, -8.53162e-03, -1.20389e-01, 7.8316e-02, -1.52454e-01),
    (6.88958, 0.562, (), 29.340662, 9.80253e-02, 3.02491e-02, -1.69318e-02, 1.09637e-01),
    (-1.90564, 0.5, L3, 1.339694, -2.59577e-02, 2.2657e-02, 8.40715e-03, -1.08247e-02),
    (-1.41409, 0.748, (), 0.142064, 4.05416e-02, 4.71296e-03, 3.27502e-02, -6.17456e-04),
    (-4.07088, 0.7, L4, 0.69957, -2.6004e-02, 1.12674e-02, -5.6903e-04, -6.43115e-05),
    (13.18805, 0.41, (), 0, -5.06441e-02, 7.33496e-03, -1.39689e-03, 1.05734e-04),
    (0.0, 0.3, FILTER),
    (0.0, 0.46, ()),
]  # fmt: skip


def build(rows, object_distance, main=WAVELENGTHS[1]):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=max(FIELDS), flds=list(FIELDS))
    osp["wvls"] = WvlSpec([(w, 1.0) for w in (WAVELENGTHS[0], main, WAVELENGTHS[2])], ref_wl=1)
    sm.do_apertures = False
    sm.gaps[0].thi = object_distance
    for number, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *glass])
        if number == STOP:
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
    """Surfaces first to last in air, at the wavelength of the printed values."""
    return build(ROWS[first - 1 : last], 1e10, E)["analysis_results"]["parax_data"].fod.efl


fod = build(ROWS, 1e10)["analysis_results"]["parax_data"].fod
lens = build(ROWS, START)["seq_model"]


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


# The rays fill the paraxial entrance pupil.
largest = 0.0
for angle in FIELDS:
    direction, centre = field(math.radians(angle))
    for wavelength in WAVELENGTHS:
        for py in (1.0, -1.0):  # top and bottom edge rays
            start = np.array([0.0, centre + py * EPD / 2, 0.0])
            try:
                ray = trace.trace(lens, start, direction, wavelength)[0]
            except TraceError:  # total reflection or a missed surface: no light
                continue
            largest = max(largest, math.hypot(*ray[-1][0][:2]))

guess = math.atan(IMAGE_HEIGHT / fod.efl)
angle = brentq(lambda a: chief_height(a) - IMAGE_HEIGHT, 0.9 * guess, 1.05 * guess)

scale = chief_height(1e-3) / math.tan(1e-3)  # height of a small angle, in the image plane
print(
    json.dumps(
        {
            "f": focal_length(1, 10),
            "f_1_2": focal_length(1, 2),
            "f_3_4": focal_length(3, 4),
            "f_5_6": focal_length(5, 6),
            "f_7_8": focal_length(7, 8),
            "dist": 100 * (IMAGE_HEIGHT / (scale * math.tan(angle)) - 1),
            "zemax_f": abs(fod.efl),
            "zemax_bf": fod.bfl,
            "zemax_ih": largest,
        }
    )
)
