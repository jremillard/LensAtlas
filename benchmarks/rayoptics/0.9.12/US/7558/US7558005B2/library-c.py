"""US7558005B2/library-c: four-element aspheric imaging lens, f = 4.57. RayOptics 0.9.12."""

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
VIGNETTING = {32.2: (-0.182537, 0.182554)}  # field angle: VDY, VCY, only for zemax_ih
EPD = 1.54
STOP = 1
START = 2.0  # object plane in front of the first vertex for the traced rays
IMAGE_HEIGHT = 2.85

L1 = (1.69008, 53.2)
L2 = (1.632, 23.4)
L3 = L4 = (1.53318, 57.0)
FILTER = (1.5168, 64.2)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A10
    (1.50432, 0.67, L1, -0.07531, 7.58325e-03, -1.22299e-02, 3.49701e-02, -4.58337e-02),  # stop
    (5.066, 0.142, (), 0, -4.05709e-02, -9.69446e-02, 1.61929e-02, -1.16837e-01),
    (-9.31311, 0.4, L2, 0, -9.07281e-03, -1.20741e-01, 8.01632e-02, -1.54025e-01),
    (6.60083, 0.569, (), 29.18577, 9.77258e-02, 3.08518e-02, -1.32978e-02, 1.12021e-01),
    (-1.88655, 0.496, L3, 1.323874, -2.3112e-02, 2.33887e-02, 7.69382e-03, -1.11013e-02),
    (-1.41742, 0.753, (), 0.144271, 4.25056e-02, 6.18286e-03, 3.23716e-02, -1.21572e-03),
    (-3.92321, 0.7, L4, 0.628952, -2.4893e-02, 1.13065e-02, -5.71092e-04, -6.60843e-05),
    (14.3304, 0.42, (), 0, -5.10307e-02, 7.39725e-03, -1.39838e-03, 1.05302e-04),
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
    vdy, vcy = VIGNETTING.get(angle, (0.0, 0.0))
    for wavelength in WAVELENGTHS:
        for py in (1.0, -1.0):  # top and bottom edge rays
            height = (vdy + py * (1 - vcy)) * EPD / 2
            start = np.array([0.0, centre + height, 0.0])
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
