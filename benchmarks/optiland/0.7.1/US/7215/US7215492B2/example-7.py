"""US7215492B2/example-7: four-element camera module lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
EPD = 4.72 / 4.0  # F-number not given

L1 = (1.6935, 53.2)
L2 = L4 = (1.583, 30.0)
L3 = (1.5318, 56.0)

ROWS = [  # radius, thickness, glass, k, A4 to A12
    (INF, 0.1, None),
    (2.752, 0.71, L1, 3.3816, -1.4458e-02, -1.0763e-03, -5.1909e-03, 0, 0),
    (22.735, 0.35, None, 50, -6.9258e-03, 3.4087e-03, 0, 0, 0),
    (-11.479, 0.6, L2, -26.69, -9.2511e-02, 2.2094e-02, -8.6029e-03, 0, 0),
    (2.824, 0.27, None, -11.525),
    (9.304, 1.31, L3, 24.225),
    (-2.623, 0.74, None, -0.83746, -3.8641e-02, 1.9575e-02, -4.4289e-03, 4.6856e-04, 8.3522e-05),
    (2.323, 0.93, L4, -3.4968, -8.9869e-02, 2.033e-02, -1.9985e-03, -8.8233e-05, 2.3698e-05),
    (1.474, 1.0, None, -3.6266, -4.8529e-02, 1.0475e-02, -1.4475e-03, 9.9754e-05, -2.601e-06),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.192909, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7215492B2/example-7")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    extra = {}
    if shape:
        conic, *terms = shape
        extra = {"conic": conic}
        if terms:
            extra["surface_type"] = "even_asphere"
            extra["coefficients"] = [0.0, *terms]  # starts with r^2
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == 1,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(D, is_primary=True)

y, u = lens.paraxial.marginal_ray()
out = {"f": value(lens.paraxial.f2()), "bf": -value(y[-2]) / value(u[-2])}
print(json.dumps(out))
