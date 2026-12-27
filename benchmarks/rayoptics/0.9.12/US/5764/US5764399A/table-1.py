"""US5764399A/table-1: f-theta laser scanning lens with toroids. RayOptics 0.9.12.

First-order data do not fit the toroids, so the focal length in YZ is taken from a real ray close
to the axis. The rays start on a plane 10 mm in front of the lens.
"""

import json
import math

import numpy as np
from opticalglass.opticalmedium import InterpolatedMedium
from rayoptics.elem.profiles import YToroid
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from scipy.optimize import newton

WAVELENGTHS = (770.0, 780.0, 790.0)
MAIN = 780.0
START = 10.0
STOP = 3


def glass(name, *indices):
    return InterpolatedMedium(name, pairs=list(zip(WAVELENGTHS, indices)))


BSL7 = glass("S-BSL7", 1.510934, 1.5107229, 1.5105174)
TIM2 = glass("S-TIM2", 1.6094527, 1.6090681, 1.6086962)
BSM16 = glass("S-BSM16", 1.6136332, 1.6133735, 1.6131211)
LAL18 = glass("S-LAL18", 1.7203985, 1.7200636, 1.7197382)
TIH14 = glass("S-TIH14", 1.7446238, 1.7440176, 1.7434333)

ROWS = [  # radius in YZ (0 is flat), thickness, material, radius in XZ of a toroid
    (0.0, 4.0, BSL7, 43.41),
    (0.0, 84.91, None, None),
    (0.0, 95.0, None, None),  # stop
    (-578.37, 15.335, TIM2, None),
    (0.0, 4.0, None, 71.395),
    (1217.997, 30.0, BSM16, None),
    (-173.805, 1.79, None, None),
    (0.0, 20.175, LAL18, None),
    (-269.029, 8.67, None, -51.338),
    (-212.56, 10.0, TIH14, None),
    (-758.178, 275.419, None, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=5.0)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=30.6, flds=[0.0, 15.3, 30.6])
osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
sm.do_apertures = False
sm.gaps[0].thi = START
for i, (radius, thickness, material, radius_x) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *([material] if material else [])])
    if radius_x:
        sm.ifcs[i].profile = YToroid(c=1 / radius if radius else 0.0, cR=1 / radius_x)
    if i == STOP:
        sm.set_stop()
opm.update_model()


def launch(y, angle, wavelength):
    a = math.radians(angle)
    start, direction = np.array([0.0, y, 0.0]), np.array([0.0, math.sin(a), math.cos(a)])
    return trace.trace(sm, start, direction, wavelength)[0]


def image_height(angle, wavelength):
    """Of the ray through the center of the stop."""
    guess = -(START + 4.0 / 1.51 + 84.91) * math.tan(math.radians(angle))  # straight to the stop
    start = newton(lambda y: launch(y, angle, wavelength)[STOP][0][1], guess, tol=1e-12)
    return float(launch(start, angle, wavelength)[-1][0][1])


ray = launch(1e-3, 0.0, MAIN)
focal = float(-1e-3 / (ray[-2][1][1] / ray[-2][1][2]))
out = {"f": focal}
main = image_height(30.6, MAIN)
out["lateral_0p77"] = image_height(30.6, 770.0) - main
out["lateral_0p79"] = image_height(30.6, 790.0) - main
for key, angle in (("linearity_10", 10.0), ("linearity_24p5", 24.5)):
    out[key] = image_height(angle, MAIN) - 300.0 * math.radians(angle)  # 300: the printed focal length
print(json.dumps(out))
