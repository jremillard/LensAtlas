"""LensLibrary/dblamici_prism_spect1: double Amici prism between two ideal lenses. RayOptics 0.9.12.

The ideal lenses are the package's thin lens, whose construction wavelength is set to that of the
ray so that its power does not change with wavelength.
"""

import json
import math

import numpy as np
from rayoptics.elem.surface import DecenterData, Rectangular
from rayoptics.environment import OpticalModel, WvlSpec
from rayoptics.oprops.thinlens import ThinLens
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTHS = (450.0, 550.0, 650.0)
EPD = 20.0
OBJECT = 100.0
LAK22, SF66 = ("N-LAK22", "Schott"), ("SF66", "Schott")
IDEAL = {1: 100.0, 13: 100.0}  # surface: focal length
APERTURES = {3: 14.0, 6: 16.41078157, 8: 16.4, 11: 14.0}  # surface: half width of the square

# Surface: (thickness, material), or a coordinate break
# ("CB", thickness, decenter x, decenter y, tilt x, tilt y, tilt z). All surfaces are flat.
ROWS = [
    (10.0, None),  # ideal lens, stop
    ("CB", 0.0, 0, 0, 16.0, 0, 0),
    (15.0, LAK22),
    ("CB", 0.0, 0, 0, -16.0, 0, 0),
    ("CB", 0.0, 0, 2.516014866, -32.56306486, 0, 0),
    (18.0, SF66),
    ("CB", 0.0, 0, -11.4951377, 65.12612972, 0, 0),
    (12.0, LAK22),
    ("CB", 0.0, 0, 9.706243378, -32.56306486, 0, 0),
    ("CB", 0.0, 0, 0, -16.0, 0, 0),
    (15.0, None),
    ("CB", 0.0, 0, -4.301180787, 16.0, 0, 0),
    (100.0, None),  # ideal lens
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT
medium = ()
for i, row in enumerate(ROWS, start=1):
    if row[0] == "CB":
        _, thickness, x, y, tx, ty, tz = row
        sm.add_surface([0.0, thickness, *medium])
        # The package's alpha and beta are left-handed.
        sm.ifcs[i].interact_mode = "phantom"
        sm.ifcs[i].decenter = DecenterData("decenter", x=x, y=y, alpha=-tx, beta=-ty, gamma=tz)
        sm.ifcs[i].decenter.update()
    else:
        medium = row[1] or ()
        sm.add_surface([0.0, row[0], *medium])
for i, focal in IDEAL.items():
    sm.ifcs[i] = ThinLens(power=1 / focal)
for ifc in sm.ifcs:
    ifc.max_aperture = 1e10
for i, half in APERTURES.items():
    sm.ifcs[i].clear_apertures = [Rectangular(x_half_width=half, y_half_width=half)]
sm.stop_surface = 1
sm.update_model()  # the element model cannot represent these interfaces


def distance(px, py, wavelength):
    """The stop is the first surface."""
    for i in IDEAL:
        sm.ifcs[i].phase_element.ref_wl = wavelength
    direction = np.array([px * EPD / 2, py * EPD / 2, OBJECT])
    direction /= np.linalg.norm(direction)
    try:
        ray, _, _ = trace.trace(sm, np.zeros(3), direction, wavelength, check_apertures=True)
    except TraceError:
        return 0.0
    return math.hypot(ray[-1][0][0], ray[-1][0][1])


largest = max(
    distance(r * math.cos(t), r * math.sin(t), w)
    for w in WAVELENGTHS
    for r in np.linspace(0, 1, 41)
    for t in np.linspace(0, 2 * math.pi, 145)
)
print(json.dumps({"zemax_ih": float(largest)}))
