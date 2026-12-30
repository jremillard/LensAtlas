# Lithography lens for 365 nm, NA 0.6, embodiment 2

- lens: US5781278A/table-2-1
- source: US5781278A
- example: Table 2-1, in text.md
- type: lithography, lenses
- elements: 30
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.365
- reading: AI

## Description

A reduction lens for wafer steppers with the light of the i-line of a mercury lamp (365 nm), by
Nikon, from the patent "Projection optical system and exposure apparatus with the same". Six groups
of lenses, telecentric on both sides.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 365 nm, the wavelength of the lens.

## System

- Object at a distance of 90.225 from surface 1.
- Stop: not given in the text. Use surface 38. No expected value depends on it.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.35.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6851.395 | 8.182 | 1.61298 |  |
| 2 | 246.225 | 16.906 | air |  |
| 3 | 517.5681 | 32.888 | 1.61536 |  |
| 4 | -232.9077 | 0.902 | air |  |
| 5 | 146.8757 | 26.59 | 1.61536 |  |
| 6 | 1911.955 | 0.903 | air |  |
| 7 | 169.5315 | 22.084 | 1.61536 |  |
| 8 | 25178.6 | 1.772 | air |  |
| 9 | -7266.279 | 8.185 | 1.61298 |  |
| 10 | 84.3316 | 16.652 | air |  |
| 11 | 244.9699 | 20.72 | 1.48734 |  |
| 12 | -205.5097 | 0.728 | air |  |
| 13 | -1728.434 | 17.953 | 1.61536 |  |
| 14 | 98.4542 | 23.685 | air |  |
| 15 | -111.0123 | 8.182 | 1.61536 |  |
| 16 | 341.7017 | 21.104 | air |  |
| 17 | -90.7405 | 13.959 | 1.61536 |  |
| 18 | 1333.039 | 0.902 | air |  |
| 19 | 1304.85 | 33.414 | 1.48734 |  |
| 20 | -141.7484 | 0.454 | air |  |
| 21 | -264.7716 | 21.814 | 1.61536 |  |
| 22 | -157.3343 | 0.448 | air |  |
| 23 | -7516.365 | 21.622 | 1.61536 |  |
| 24 | -286.8157 | 0.436 | air |  |
| 25 | 366.7347 | 26.507 | 1.61536 |  |
| 26 | -706.3639 | 29.739 | air |  |
| 27 | 199.2807 | 33.165 | 1.61536 |  |
| 28 | -12995.79 | 1.28 | air |  |
| 29 | 201.9746 | 22.333 | 1.61536 |  |
| 30 | 113.1426 | 1.314 | air |  |
| 31 | 110.8532 | 19.043 | 1.61298 |  |
| 32 | 101.5754 | 33.988 | air |  |
| 33 | -218.6237 | 8.182 | 1.61298 |  |
| 34 | 221.9277 | 22.697 | air |  |
| 35 | -124.6247 | 14.409 | 1.61298 |  |
| 36 | 300.1276 | 0.896 | air |  |
| 37 | 297.2404 | 20.937 | 1.48734 |  |
| 38 | -466.9718 | 25.139 | air |  |
| 39 | -485.0903 | 23.045 | 1.48734 |  |
| 40 | -163.4441 | 0.445 | air |  |
| 41 | 383.8778 | 27.879 | 1.48734 |  |
| 42 | -305.766 | 0.447 | air |  |
| 43 | 718.0262 | 22.727 | 1.61536 |  |
| 44 | -1333.938 | 20.404 | air |  |
| 45 | -181.4212 | 23.105 | 1.61298 |  |
| 46 | -229.5785 | 0.444 | air |  |
| 47 | 427.7353 | 22.727 | 1.61536 |  |
| 48 | 3021.201 | 0.446 | air |  |
| 49 | 146.0685 | 32.017 | 1.48734 |  |
| 50 | 1070.177 | 0.437 | air |  |
| 51 | 112.8568 | 32.142 | 1.48734 |  |
| 52 | 370.6126 | 4.663 | air |  |
| 53 | 716.627 | 9.489 | 1.61298 |  |
| 54 | 80.6073 | 5.583 | air |  |
| 55 | 94.12 | 23.149 | 1.48734 |  |
| 56 | 444.3578 | 0.879 | air |  |
| 57 | 246.5361 | 23.314 | 1.61298 |  |
| 58 | 116.9019 | 0.885 | air |  |
| 59 | 72.8786 | 41.314 | 1.48734 |  |
| 60 | 312.3751 | 14.121 | air |  |

The number in the material column is the index at 365 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 38 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the patent gives the numerical aperture at the image, 0.6. The one at the object is
  calculated with the magnification.
- Field: 26.7 mm is the diameter on the wafer. The height is half of it.
- With NA 0.6 the path difference on the axis is 0.033 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
