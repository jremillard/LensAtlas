"""US7558005B2/library-a: four-element aspheric imaging lens, f = 4.55. RayOptics 0.9.12."""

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
    (1.4775, 0.593, L1, 0.463216, -1.60433e-02, 1.09091e-02, -3.6842e-02, 1.95185e-02),
    (5.0682, 0.164, (), 0.0, -2.86002e-02, -1.00935e-03, -1.18821e-03, -7.57342e-04),
    (-6.8347, 0.4, L2, 0.0, 2.50805e-02, -2.94566e-02, 9.26425e-02, -9.25863e-02),
    (7.8732, 0.631, (), 14.781565, 1.23512e-01, 7.66502e-02, -5.03755e-02, 1.08034e-01),
    (-2.1226, 0.5, L3, 1.095637, -4.15616e-02, 2.88804e-03, 1.71083e-02, -1.00904e-02),
    (-1.5412, 0.748, (), 0.302832, 2.46892e-02, -2.83931e-03, 2.873e-02, 7.57955e-05),
    (-4.7352, 0.7, L4, 1.427579, -3.80804e-02, 1.29103e-02, -4.06847e-04, -1.01415e-04),
    (11.3275, 0.414, (), 0.0, -4.99104e-02, 7.34534e-03, -1.43693e-03, 1.12715e-04),
    (0.0, 0.3, FILTER),
    (0.0, 0.45, ()),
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
