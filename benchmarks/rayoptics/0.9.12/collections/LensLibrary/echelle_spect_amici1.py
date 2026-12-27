"""LensLibrary/echelle_spect_amici1: echelle spectrograph with an Amici prism as cross disperser. RayOptics 0.9.12.

The ideal lenses are the package's thin lens, whose construction wavelength is set to that of the
ray so that its power does not change with wavelength.
"""

import json
import math

import numpy as np
from rayoptics.elem.surface import DecenterData
from rayoptics.environment import OpticalModel, WvlSpec
from rayoptics.oprops.doe import DiffractionGrating
from rayoptics.oprops.thinlens import ThinLens
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTHS = (450.0, 550.0, 650.0, 750.0, 850.0)
EPD = 10.0
LAK22, SF66 = ("N-LAK22", "Schott"), ("SF66", "Schott")
IDEAL = {2: 100.0, 4: 200.0, 20: 150.0}  # surface: focal length

# Surface: (thickness, material or "REFL"), or a coordinate break
# ("CB", thickness, decenter x, decenter y, tilt x, tilt y, tilt z). All surfaces are flat.
ROWS = [
    (25.0, None),
    (100.0, None),  # ideal lens
    (200.0, None),  # slit
    (10.0, None),  # ideal lens, stop
    ("CB", 0.0, 0, 0, 0, 22.0, 0),
    (25.0, LAK22),
    ("CB", 0.0, 0, 0, 0, -22.0, 0),
    ("CB", 0.0, -5.729768088, 0, 0, -48.475, 0),
    (25.0, SF66),
    ("CB", 0.0, 26.33833065, 0, 0, 96.95, 0),
    (9.0, LAK22),
    ("CB", 0.0, -17.94194584, 0, 0, -48.475, 0),
    ("CB", 0.0, 0, 0, 0, -22.0, 0),
    (15.0, None),
    ("CB", 185.0, 3.127079924, 0, 0, 22.0, 0),
    ("CB", 0.0, -33.36708404, 0, 40.0, 0, 0),
    (0.0, "REFL"),  # echelle
    ("CB", -150.0, 0, 0, -18.24689807, 0, 0),
    ("CB", 0.0, -27.08806582, 7.486272039, 2.857174584, 10.22409681, 0),
    (-150.0, None),  # ideal lens
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=2)
sm.do_apertures = False
sm.gaps[0].thi = 1.0  # the rays start on a plane in front of surface 1
medium = ()
for i, row in enumerate(ROWS, start=1):
    if row[0] == "CB":
        _, thickness, x, y, tx, ty, tz = row
        sm.add_surface([0.0, thickness, *medium])
        # The package's alpha and beta are left-handed.
        sm.ifcs[i].interact_mode = "phantom"
        sm.ifcs[i].decenter = DecenterData("decenter", x=x, y=y, alpha=-tx, beta=-ty, gamma=tz)
        sm.ifcs[i].decenter.update()
    elif row[1] == "REFL":
        sm.add_surface([0.0, row[0], "REFL"])
    else:
        medium = row[1] or ()
        sm.add_surface([0.0, row[0], *medium])
for i, row in enumerate(ROWS, start=1):
    sm.gaps[i].thi = row[1] if row[0] == "CB" else row[0]
for i, focal in IDEAL.items():
    sm.ifcs[i] = ThinLens(power=1 / focal)
sm.stop_surface = 4
sm.ifcs[17].phase_element = DiffractionGrating(grating_lpmm=25.0, order=-55, interact_mode="reflect")
sm.update_model()  # the element model cannot represent these interfaces

# The last lens is met by light that runs towards -z: it converges to z = -150.
last = sm.ifcs[20].phase_element
last.obj_pt, last.ref_pt = np.array([0.0, 0.0, -IDEAL[20]]), np.array([0.0, 0.0, 1e10])


def distance(px, py, wavelength):
    for i in IDEAL:
        sm.ifcs[i].phase_element.ref_wl = wavelength
    start = np.array([px * EPD / 2, py * EPD / 2, 0.0])
    try:
        ray, _, _ = trace.trace(sm, start, np.array([0.0, 0.0, 1.0]), wavelength)
    except TraceError:
        return 0.0
    return math.hypot(ray[-1][0][0], ray[-1][0][1])


largest = max(
    distance(r * math.cos(t), r * math.sin(t), w)
    for w in WAVELENGTHS
    for r in np.linspace(0, 1, 41)
    for t in np.linspace(0, 2 * math.pi, 145)
)
print(json.dumps({"zemax_h": float(largest)}))
